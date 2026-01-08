"""
Conceptual predictive scaler controller (demo).

What it does:
  - Periodically calls the ML service (/predict) for a CPU utilization forecast
  - Patches the target HPA's maxReplicas up/down based on predicted utilization

This is a demo sketch, not a production-ready operator.
"""

from __future__ import annotations

import os
import time
from dataclasses import dataclass

import requests
from kubernetes import client, config


@dataclass(frozen=True)
class Settings:
    namespace: str = os.environ.get("NAMESPACE", "default")
    hpa_name: str = os.environ.get("HPA_NAME", "ml-predictive-scaler-hpa")
    ml_url: str = os.environ.get("ML_PREDICT_URL", "http://ml-predictive-scaler-service/predict")
    loop_seconds: int = int(os.environ.get("LOOP_SECONDS", "15"))
    horizon_minutes: int = int(os.environ.get("HORIZON_MINUTES", "5"))
    min_max_replicas: int = int(os.environ.get("MIN_MAX_REPLICAS", "2"))
    max_max_replicas: int = int(os.environ.get("MAX_MAX_REPLICAS", "20"))

    # Simple thresholds for the demo.
    scale_up_util: float = float(os.environ.get("SCALE_UP_UTIL", "70"))
    scale_down_util: float = float(os.environ.get("SCALE_DOWN_UTIL", "30"))


def load_kube_config() -> None:
    try:
        config.load_incluster_config()
        print("Loaded in-cluster Kubernetes config")
    except Exception:
        config.load_kube_config()
        print("Loaded local kubeconfig")


def fetch_prediction(settings: Settings) -> float:
    resp = requests.post(
        settings.ml_url,
        json={"horizon_minutes": settings.horizon_minutes},
        timeout=5,
    )
    resp.raise_for_status()
    data = resp.json()
    return float(data["predicted_cpu_utilization"])


def patch_hpa_max_replicas(api: client.AutoscalingV2Api, settings: Settings, new_max: int) -> None:
    patch = {"spec": {"maxReplicas": new_max}}
    api.patch_namespaced_horizontal_pod_autoscaler(
        name=settings.hpa_name,
        namespace=settings.namespace,
        body=patch,
    )


def get_hpa(api: client.AutoscalingV2Api, settings: Settings) -> client.V2HorizontalPodAutoscaler:
    return api.read_namespaced_horizontal_pod_autoscaler(
        name=settings.hpa_name,
        namespace=settings.namespace,
    )


def clamp(v: int, lo: int, hi: int) -> int:
    return max(lo, min(hi, v))


def main() -> None:
    settings = Settings()
    load_kube_config()
    api = client.AutoscalingV2Api()

    print(
        "Starting predictive scaler loop:",
        {
            "namespace": settings.namespace,
            "hpa": settings.hpa_name,
            "ml_url": settings.ml_url,
            "loop_seconds": settings.loop_seconds,
        },
    )

    while True:
        try:
            pred = fetch_prediction(settings)
            hpa = get_hpa(api, settings)
            current_max = int(hpa.spec.max_replicas)

            desired_max = current_max
            if pred >= settings.scale_up_util:
                desired_max = current_max + 1
            elif pred <= settings.scale_down_util:
                desired_max = current_max - 1

            desired_max = clamp(desired_max, settings.min_max_replicas, settings.max_max_replicas)

            print(
                "prediction",
                {
                    "predicted_cpu_util": round(pred, 2),
                    "current_hpa_max": current_max,
                    "desired_hpa_max": desired_max,
                },
            )

            if desired_max != current_max:
                patch_hpa_max_replicas(api, settings, desired_max)
                print(f"patched HPA {settings.hpa_name}: maxReplicas {current_max} -> {desired_max}")
        except Exception as e:
            # Keep running in demo environments.
            print(f"controller loop error: {e!r}")

        time.sleep(settings.loop_seconds)


if __name__ == "__main__":
    main()

