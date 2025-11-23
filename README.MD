# Flask + Redis Page Counter (Docker + Docker Compose)

Simple demo project: a Flask app running in Docker, using Redis to store a page-view counter.
Every time you refresh the page, the number goes up.

## How to run

Open a terminal in the project folder and run:

docker-compose up --build

Then open this in your browser:
http://localhost:5000

## Project structure

.
├── Dockerfile
├── docker-compose.yaml
├── app.py
├── requirements.txt
└── templates/
    └── index.html

## Requirements

- Docker
- Docker Compose

