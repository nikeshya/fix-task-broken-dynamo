FROM python:3.11-slim@sha256:4fefca0f6e2ffe1ea04a1e30dfa208e843e07b3bfcbf36e0a8e2e56cc23b3a77

RUN pip install --no-cache-dir pytest==8.3.3 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
