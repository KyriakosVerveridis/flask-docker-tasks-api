class Task:
    def __init__(self, id, title, done=False):
        self.id = id
        self.title = title
        self.done = done

    def to_dict(self):
        return {"id": self.id, "title": self.title, "done": self.done}

# temporary database"
tasks_db = [
    Task(1, "Build Docker API"),
    Task(2, "Learn Flask Blueprints")
]