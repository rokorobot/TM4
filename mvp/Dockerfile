FROM python:3.11-slim

WORKDIR /app

# No dependencies needed (stdlib only)
COPY runtime/ runtime/
COPY scripts/ scripts/

# Default: show help
CMD ["python", "-m", "scripts.run_once", "--help"]
