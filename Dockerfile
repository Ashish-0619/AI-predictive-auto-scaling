FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY ml_model_app.py /app/ml_model_app.py

EXPOSE 5000

ENV MODEL_PATH=/app/predictive_cpu_model.pkl

CMD ["python", "/app/ml_model_app.py"]

