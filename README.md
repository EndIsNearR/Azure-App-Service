# Azure CI/CD Demo App

Simple Flask app with a health endpoint, ready for Docker and CI/CD.

## Run locally

1) Install dependencies:

- `pip install -r app/requirements.txt`

2) Start the app:

- `python app/src/app.py`

Open: http://localhost:8080

## Run tests

- `pytest app/tests`

## Build and run with Docker

- `docker build -t demo-app ./app`
- `docker run -p 8080:8080 demo-app`

## Endpoints

- `/` returns a JSON welcome message
- `/health` returns health status
