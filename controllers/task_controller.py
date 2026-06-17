from models import TASKS, Task
from datetime import datetime



def get_all_tasks(done = None):

    if done is not None:
        if done.lower() == "true":
            result = [t for t in TASKS if t.done == True]
            return {"data" : [t.to_dict() for t in result] }
        
        if done.lower() == "false":
            result = [t for t in TASKS if t.done == False]
            return {"data" : [t.to_dict() for t in result] }
        
    result = TASKS

    return {"data" : [t.to_dict() for t in result] }

def get_task_id(id):
    
    t = next((t for t in TASKS if t.id == id), None)
    if t is None:
        return None, f"Tache {id} introuvable."
       
    return  t.to_dict(), None

def create_task(body):

    if not body or not body.get("titre"):
        return None, "Le champ 'titre' est obligatoire."
 
    task = Task(
        titre=body["titre"],
        desc=body.get("description", ""),
        done=body.get("done", False),
    )
    TASKS.append(task)
    return task.to_dict(), None
 
 
def update_task(id, body):

    task = next((t for t in TASKS if t.id == id), None)
    if task is None:
        return None, f"Tâche {id} introuvable."
 
    if not body:
        return None, "Corps de la requête manquant ou invalide."
 
    if "titre" in body:
        if not body["titre"]:
            return None, "Le champ 'titre' ne peut pas être vide."
        task.titre = body["titre"]
 
    if "description" in body:
        task.description = body["description"]
 
    if "done" in body:
        if not isinstance(body["done"], bool):
            return None, "Le champ 'done' doit être un booléen."
        task.done = body["done"]
 
    task.updated_at = datetime.now().isoformat(timespec="seconds")
    return task.to_dict(), None
 
 
def delete_task(id):

    task = next((t for t in TASKS if t.id == id), None)
    if task is None:
        return False, f"Tâche {id} introuvable."
 
    TASKS.remove(task)
    return True, None