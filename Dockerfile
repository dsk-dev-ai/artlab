FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /art

COPY pyproject.toml README.md ./
COPY artlab ./artlab

RUN pip install --no-cache-dir .

ENTRYPOINT ["artlab"]
CMD ["--help"]
