FROM python:3.11-slim

RUN apt-get update && \
    apt-get install -y --no-install-recommends ffmpeg curl && \
    rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir huggingface-hub

WORKDIR /app

COPY . /tmp/build/

ARG HF_TOKEN=""
ENV HF_TOKEN=${HF_TOKEN}

RUN \
    if [ -d /tmp/build/assets ]; then \
        mkdir -p /app/assets && cp -r /tmp/build/assets/. /app/assets/; \
    fi && \
    python /tmp/build/fetch_media.py /tmp/build/media.toml \
        --task-name audio-visual-dub-detection-noise_strong \
        --output-dir /app/assets && \
    rm -rf /tmp/build

# Lift lecture.mp4 up to /app/ per instruction.md.
RUN mv /app/assets/lecture.mp4 /app/lecture.mp4 && rmdir /app/assets 2>/dev/null || true
