FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HELIX_HOST=127.0.0.1 HELIX_DB=/data/helix.sqlite3
WORKDIR /app
COPY helix /app/helix
RUN useradd --uid 10001 --create-home helix && mkdir -p /data && chown helix:helix /data
USER helix
EXPOSE 8080
CMD ["python", "-m", "helix.server"]
