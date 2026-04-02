from flask import Blueprint, jsonify, request

from utils.auth_middleware import auth_required
from utils.storage import load_json, save_json

TASKS_FILE = "./data/tasks.json"

tasks_bp = Blueprint("tasks_bp", __name__, url_prefix="/tasks")


@tasks_bp.route("/", methods=["GET"])
@auth_required
def get_tasks():
    tasks = load_json(TASKS_FILE)
    user_tasks = [t for t in tasks if t["user_id"] == request.user_id]
    if not user_tasks:
        return jsonify({"message": "No tasks found"}), 200
    return jsonify(user_tasks)


@tasks_bp.route("/", methods=["POST"])
@auth_required
def create_task():
    tasks = load_json(TASKS_FILE)
    user_id = request.user_id

    user_tasks = [task for task in tasks if task["user_id"] == user_id]
    task_id = user_tasks[-1]["id"] + 1 if user_tasks else 1

    new_task = {"id": task_id, "user_id": user_id, "title": request.json["title"]}
    tasks.append(new_task)
    save_json(TASKS_FILE, tasks)
    return jsonify(new_task), 201


@tasks_bp.route("/<int:task_id>", methods=["PUT"])
@auth_required
def update_task(task_id):
    tasks = load_json(TASKS_FILE)

    task_to_update = next(
        (
            task
            for task in tasks
            if task["id"] == task_id and task["user_id"] == request.user_id
        ),
        None,
    )
    if not task_to_update:
        return jsonify({"error": "Task not found"}), 404

    task_to_update["title"] = request.json.get("title", task_to_update["title"])
    save_json(TASKS_FILE, tasks)
    return jsonify(task_to_update)


@tasks_bp.route("/<int:task_id>", methods=["DELETE"])
@auth_required
def delete_task(task_id):
    tasks = load_json(TASKS_FILE)
    task_to_delete = next(
        (
            task
            for task in tasks
            if task["id"] == task_id and task["user_id"] == request.user_id
        ),
        None,
    )
    if not task_to_delete:
        return jsonify({"error": "Task not found"}), 404
    tasks = [task for task in tasks if task != task_to_delete]
    save_json(TASKS_FILE, tasks)
    return jsonify({"message": "Task deleted"})
