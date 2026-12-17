# Bug Tracker Delivery Pipeline

A small FastAPI and MySQL bug tracker with a CI pipeline that tests every change and blocks broken code from being merged.

## What the pipeline does
1. Lints the code with Ruff
2. Scans dependencies with pip-audit
3. Builds and starts the app and database with Docker Compose
4. Runs API tests with pytest

## Run it locally

    cp .env.example .env
    docker compose up -d --build --wait

Then open http://localhost:8000/docs
