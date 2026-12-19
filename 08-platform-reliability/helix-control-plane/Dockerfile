FROM python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
LABEL org.opencontainers.image.source="https://github.com/shai-ar/engineering-intelligence-lab" \
      org.opencontainers.image.title="HELIX — Enterprise Reliability Intelligence & Control Plane" \
      org.opencontainers.image.licenses="LicenseRef-Proprietary" \
      org.opencontainers.image.version="1.0.0"
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HELIX_HOST=127.0.0.1 HELIX_DB=/data/helix.sqlite3
WORKDIR /app
COPY --chmod=0444 NOTICE.md THIRD_PARTY.md /app/
COPY --chmod=0555 helix /app/helix
RUN useradd --uid 10001 --create-home helix && mkdir -p /data && chown helix:helix /data
USER helix
EXPOSE 8080
CMD ["python", "-B", "-m", "helix", "serve"]
