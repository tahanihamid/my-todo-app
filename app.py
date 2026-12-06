import logging
import time
from flask import Flask, jsonify, request
from prometheus_client import Counter, Histogram, generate_latest

logging.basicConfig(
    level=logging.INFO,
    format='{"time": "%(asctime)s", "level": "%(levelname)s", "message": "%(message)s"}'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

tasks = []

REQUEST_COUNT = Counter("app_requests_total", "Total number of requests", ["method", "endpoint", "status"])
REQUEST_TIME = Histogram("app_request_duration_seconds", "How long a request takes", ["endpoint"])

@app.before_request
def start_timer():
    request.start_time = time.time()

@app.after_request
def record_metrics(response):
    if request.path != "/metrics":
        duration = time.time() - request.start_time
        REQUEST_COUNT.labels(request.method, request.path, response.status_code).inc()
        REQUEST_TIME.labels(request.path).observe(duration)
    return response

@app.route("/")
def home():
    logger.info("home page opened")
    return "Hello, this is my todo app - Tahani Hamid 20222022784"

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/tasks", methods=["GET"])
def get_tasks():
    logger.info("getting all tasks")
    return jsonify(tasks)

@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json(silent=True)
    if not data or "title" not in data:
        logger.warning("someone tried to add a task without a title")
        return jsonify({"error": "title is required"}), 400

    new_id = tasks[-1]["id"] + 1 if tasks else 1
    task = {"id": new_id, "title": data["title"]}
    tasks.append(task)
    logger.info(f"new task added with id {new_id}")
    return jsonify(task), 201

@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            logger.info(f"task {task_id} deleted")
            return jsonify({"message": "task deleted"})

    logger.error(f"task {task_id} not found")
    return jsonify({"error": "task not found"}), 404

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": "text/plain"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
