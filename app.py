import os
from flask import Flask
from extensions import db
from routes import tasks_bp

app = Flask(__name__)

# Config from .env.dev
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize DB with App
db.init_app(app)

app.register_blueprint(tasks_bp)

if __name__ == '__main__':
    with app.app_context():
        # Create tables if they don't exist
        db.create_all()
    app.run(host='0.0.0.0', port=5000)