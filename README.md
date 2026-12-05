# My Todo App

This is my final project for Software Deployment and Maintenance.

Tahani Hamid - 20222022784

## Endpoints

| Method | URL | What it does |
|--------|-----|--------------|
| GET | / | home page |
| GET | /health | checks if the app is running |
| GET | /tasks | shows all tasks |
| POST | /tasks | adds a new task |
| DELETE | /tasks/id | deletes a task |

## How to run

    pip install -r requirements.txt
    python app.py

Then open http://localhost:8000

## How to run the tests

    python -m pytest -v

 ## Run with Docker

    docker compose up --build

Then open http://localhost:8000/health

To stop it press Ctrl + C and then:

    docker compose down