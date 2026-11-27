FROM python:3.11-slim-bookworm

ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PYTHONUNBUFFERED=1
ENV PYSPARK_PYTHON=python3

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        openjdk-17-jre-headless \
        procps \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Create a non-root application user
RUN groupadd --gid 1000 spark \
    && useradd --uid 1000 --gid 1000 \
        --create-home --shell /bin/bash spark \
    && chown -R spark:spark /app

ENV HOME=/home/spark

USER spark

CMD ["spark-submit", "--version"]
