"""
Minimal ML model serving app (demo).

Endpoints:
  - GET  /health  -> {"status":"ok"}
  - POST /predict -> returns a simple CPU utilization forecast

This is intentionally simple: it trains (or loads) a tiny regression model that
predicts CPU utilization (%) from time-of-day and day-of-week features.
"""

from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
from flask import Flask, jsonify, request
from joblib import dump, load
from sklearn.linear_model import Ridge


MODEL_PATH = Path(os.environ.get("MODEL_PATH", "predictive_cpu_model.pkl"))

app = Flask(__name__)


def _utc_now() -> datetime:
    return datetime.now(tz=timezone.utc)


def _features_for_dt(dt: datetime) -> np.ndarray:
    # Features: sin/cos minute-of-day, one-hot-ish weekday via sin/cos
    minute_of_day = dt.hour * 60 + dt.minute
    tod = 2 * np.pi * (minute_of_day / (24 * 60))
    dow = 2 * np.pi * (dt.weekday() / 7.0)
    return np.array(
        [
            np.sin(tod),
            np.cos(tod),
            np.sin(dow),
            np.cos(dow),
        ],
        dtype=np.float32,
    )


def _make_training_data(n_days: int = 60, points_per_day: int = 96) -> tuple[np.ndarray, np.ndarray]:
    """
    Create synthetic utilization curves with a daily pattern + weekday effect + noise.
    """
    start = _utc_now().replace(hour=0, minute=0, second=0, microsecond=0)
    xs: list[np.ndarray] = []
    ys: list[float] = []

    for day in range(n_days):
        for p in range(points_per_day):
            minutes = int(p * (24 * 60 / points_per_day))
            dt_py = start + timedelta(days=day, minutes=minutes)

            x = _features_for_dt(dt_py)

            # Daily peak around mid-day; weekday slightly higher than weekend.
            minute_of_day = dt_py.hour * 60 + dt_py.minute
            daily = 35 + 25 * np.sin(2 * np.pi * (minute_of_day / (24 * 60)) - np.pi / 2)
            weekday_boost = 8 if dt_py.weekday() < 5 else -6
            noise = np.random.normal(0, 4)
            util = float(np.clip(daily + weekday_boost + noise, 5, 95))

            xs.append(x)
            ys.append(util)

    return np.stack(xs, axis=0), np.array(ys, dtype=np.float32)


def _train_model() -> Ridge:
    x, y = _make_training_data()
    model = Ridge(alpha=1.0)
    model.fit(x, y)
    return model


def _load_or_train() -> Ridge:
    if MODEL_PATH.exists():
        return load(MODEL_PATH)
    model = _train_model()
    dump(model, MODEL_PATH)
    return model


MODEL = _load_or_train()


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/predict")
def predict():
    """
    Input JSON (optional):
      - horizon_minutes: int (default 5)

    Output:
      - predicted_cpu_utilization: float (0-100)
      - horizon_minutes: int
      - timestamp_utc: iso8601
    """
    payload = request.get_json(silent=True) or {}
    try:
        horizon_minutes = int(payload.get("horizon_minutes", 5))
    except Exception:
        horizon_minutes = 5

    dt = _utc_now()
    future = datetime.fromtimestamp(dt.timestamp() + horizon_minutes * 60, tz=timezone.utc)
    x = _features_for_dt(future).reshape(1, -1)
    pred = float(np.clip(MODEL.predict(x)[0], 0.0, 100.0))

    return jsonify(
        {
            "predicted_cpu_utilization": pred,
            "horizon_minutes": horizon_minutes,
            "timestamp_utc": future.isoformat(),
        }
    )


if __name__ == "__main__":
    # Run with Flask's dev server for local/minikube demos.
    app.run(host="0.0.0.0", port=5000)

