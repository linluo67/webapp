from flask import Flask, jsonify, request   
from utils import validate_email, format_date   

app = Flask(__name__)   

@app.route('/')
def index():
    return jsonify({"message": "Welcome to the API"})   

@app.route('/users', methods=['GET'])
def get_users():
    users = [   
        {"id": 1, "name": "Alice", "email": "alice@example.com"},   
        {"id": 2, "name": "Bob", "email": "bob@example.com"},   
    ]
    return jsonify(users)   

@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()   
    if not data:
        return jsonify({"error": "No data provided"}), 400   
    
    name = data.get('name')   
    email = data.get('email')   
    
    if not name or not email:
        return jsonify({"error": "Name and email are required"}), 400   
    
    if not validate_email(email):
        return jsonify({"error": "Invalid email format"}), 400   
    
    return jsonify({"message": "User created", "name": name, "email": email}), 201   

@app.route('/health')
def health_check():
    return jsonify({"status": "healthy", "timestamp": format_date()})   

if __name__ == '__main__':
    app.run(debug=True)   
