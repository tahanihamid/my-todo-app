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
    
   ## Monitoring

The app has a /metrics endpoint that Prometheus reads every 5 seconds.

After running docker compose up --build:

- App: http://localhost:8000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (user: admin, password: admin)

The Prometheus data source is added to Grafana automatically.
The dashboard is saved in grafana/dashboards/todo-dashboard.json.
To load it: Dashboards > New > Import, then upload this file.

The dashboard shows:
- Request Count for each endpoint
- Average Response Time

## Logging (Loki)

The app logs are collected by Grafana Alloy and sent to Loki.

- Loki: http://localhost:3100
- In Grafana go to Explore and choose Loki

Example queries:
- All app logs: {container="todo-app-app-1"}
- Only errors: {container="todo-app-app-1"} | json | level="ERROR"
- Search a word: {container="todo-app-app-1"} |= "title"
