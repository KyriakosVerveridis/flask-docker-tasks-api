from models import tasks_db, Task

def get_all_tasks():
    return [t.to_dict() for t in tasks_db]

def create_task(data):
    if not data or 'title' not in data:
        return None
    new_id = len(tasks_db) + 1
    new_task = Task(new_id, data['title'])
    tasks_db.append(new_task)
    return new_task.to_dict()

def delete_task_by_id(task_id):
    global tasks_db
    initial_length = len(tasks_db)
    tasks_db = [t for t in tasks_db if t.id != task_id]
    return len(tasks_db) < initial_length