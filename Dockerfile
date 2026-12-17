# installation des dépendances ---
FROM python:3.12-slim AS build

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# image finale 
FROM python:3.12-slim

ARG APP_VERSION=dev

ENV APP_VERSION=$APP_VERSION
ENV VINCITASKS_DB=/tmp/vincitasks.db
RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*
RUN useradd --uid 10001 appuser
WORKDIR /app

COPY --from=build /install /usr/local
COPY . .
USER 10001
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health')"
CMD ["gunicorn", "-b", "0.0.0.0:8000", "wsgi:app"]

