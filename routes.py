from flask import Blueprint, jsonify, request
from controllers import get_all_tasks, create_task, delete_task_by_id

tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/tasks', methods=['GET'])
def list_tasks():
    return jsonify(get_all_tasks())

@tasks_bp.route('/tasks', methods=['POST'])
def add_task():
    result = create_task(request.json)
    if result:
        return jsonify(result), 201
    return jsonify({"error": "Invalid data"}), 400

@tasks_bp.route('/tasks/<int:task_id>', methods=['DELETE'])
def remove_task(task_id):
    if delete_task_by_id(task_id):
        return '', 204
    return jsonify({"error": "Task not found"}), 404