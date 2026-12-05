from app import app

client = app.test_client()

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}

def test_add_task():
    response = client.post("/tasks", json={"title": "test task"})
    assert response.status_code == 201
    assert response.get_json()["title"] == "test task"

def test_add_task_without_title():
    response = client.post("/tasks", json={})
    assert response.status_code == 400

def test_delete_task_not_found():
    response = client.delete("/tasks/999")
    assert response.status_code == 404