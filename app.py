"""A deliberately small Flask Task Management API for the Software Engineering Culture labs.

Teaching note: tasks are stored in memory. Data is lost when the process restarts.
This keeps the example focused on engineering workflow; it is not production storage.
"""
from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory teaching store. Replace with a database in a real application.
tasks = []
_next_id = 1


@app.get("/")
def index():
    return jsonify({
        "message": "Task Management API",
        "endpoints": {
            "health": "GET /health",
            "list_tasks": "GET /tasks",
            "create_task": "POST /tasks"
        }
    })


@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.get("/tasks")
def list_tasks():
    return jsonify(tasks), 200


@app.post("/tasks")
def create_task():
    global _next_id

    if not request.is_json:
        return jsonify({"error": "Content-Type must be application/json"}), 415

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be a JSON object"}), 400

    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "A non-empty 'title' is required"}), 400

    task = {
        "id": _next_id,
        "title": title.strip(),
        "completed": False
    }
    _next_id += 1
    tasks.append(task)
    return jsonify(task), 201


def reset_tasks():
    """Reset in-memory data; used by the test suite only."""
    global _next_id
    tasks.clear()
    _next_id = 1


if __name__ == "__main__":
    # Local development only. The container uses Gunicorn (see Dockerfile).
    app.run(host="127.0.0.1", port=5000, debug=True)
