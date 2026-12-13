FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && mkdir -p /data && useradd -m runner && chown runner /data
COPY . .
USER runner
ENV RESOLVEIQ_DB=/data/resolveiq.sqlite
EXPOSE 8000
CMD ["python","-m","uvicorn","app:app","--host","0.0.0.0","--port","8000"]
