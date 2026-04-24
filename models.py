from extensions import db

class Task(db.Model):
    __tablename__ = 'tasks'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200))
    completed = db.Column(db.Boolean, default=False)

    def to_dict(self):
        # Helper to convert object to dictionary
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }