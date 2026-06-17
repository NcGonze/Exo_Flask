from flask import Flask, jsonify, request
from models import Task, TASKS
from datetime import datetime
from routes import tasks_bp
app = Flask(__name__)

app.register_blueprint(tasks_bp)  

@app.route('/')
def home():
    return "hello world"

if __name__ == '__main__':
    
    print("URl de base : http://localhost:5000")

    app.run(debug=True, host='0.0.0.0', port=5000)