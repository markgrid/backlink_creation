# offpage-runner runtime: Python 3.12 + real Google Chrome + Xvfb (headed Chrome without a screen).
# Code is mounted from the host at /app; only dependencies live in the image. See ./run.
FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 \
    ANONYMIZED_TELEMETRY=false BROWSER_USE_AUTO_LOGIN=false BROWSER_USE_NO_UPDATE_CHECK=1

RUN apt-get update \
 && apt-get install -y --no-install-recommends libatomic1 xvfb xauth x11vnc novnc websockify fonts-noto-core fonts-noto-color-emoji ca-certificates \
 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /tmp/requirements.txt
RUN pip install -r /tmp/requirements.txt \
 && python -m playwright install --with-deps chrome \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
