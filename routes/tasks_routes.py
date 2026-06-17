from flask import Flask, jsonify, request, Blueprint
from controllers import get_all_tasks, get_task_id, create_task, update_task, delete_task
 

tasks_bp = Blueprint("tasks", __name__, url_prefix="/api/tasks")

@tasks_bp.route('', methods=["GET"])
def show_all():
    done = request.args.get("done")
    return jsonify(get_all_tasks(done)), 200

@tasks_bp.route('/<int:id>', methods=['GET'])
def show(id):
    task, error = get_task_id(id)
    if error:
        return jsonify({"error": error}), 404
    return jsonify({"data": task}), 200

@tasks_bp.route("", methods=["POST"])
def create():
    task, error = create_task(request.get_json())
    if error:
        return jsonify({"error": error}), 400
    return jsonify({"message": "Tâche créée avec succès.", "data": task}), 201
 
 
@tasks_bp.route("/<int:id>", methods=["PUT"])
def update(id):
    task, error = update_task(id, request.get_json())
    if error:
        if "introuvable" in error:
            return jsonify({"error": error}), 404
        return jsonify({"error": error}), 400
    return jsonify({"message": "Tâche mise à jour.", "data": task}), 200
 
 
@tasks_bp.route("/<int:id>", methods=["DELETE"])
def delete(id):
    success, error = delete_task(id)
    if error:
        return jsonify({"error": error}), 404
    return jsonify({"message": f"Tâche {id} supprimée avec succès."}), 200