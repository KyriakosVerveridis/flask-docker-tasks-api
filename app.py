from flask import Flask
from routes import tasks_bp

app = Flask(__name__)

# Εγγραφή των routes
app.register_blueprint(tasks_bp)

if __name__ == '__main__':
    # Το host='0.0.0.0' είναι απαραίτητο για το Docker
    app.run(host='0.0.0.0', port=5000, debug=True)