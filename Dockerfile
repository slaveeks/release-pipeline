FROM python:3.13-alpine
WORKDIR /app
RUN pip install --no-cache-dir fastapi==0.128.0 uvicorn==0.40.0
COPY app.py .
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
