from extensions import db
from models import Task

def get_all_tasks():
    # Fetch all records from 'tasks' table
    tasks = Task.query.all()
    return [task.to_dict() for task in tasks]

def create_task(data):
    if not data or 'title' not in data:
        return None
    
    # Create new Task instance
    new_task = Task(
        title=data.get('title'),
        description=data.get('description', ''),
        completed=data.get('completed', False)
    )
    
    # Save to DB
    db.session.add(new_task)
    db.session.commit()
    return new_task.to_dict()

def delete_task_by_id(task_id):
    # Find and remove task
    task = Task.query.get(task_id)
    if task:
        db.session.delete(task)
        db.session.commit()
        return True
    return False