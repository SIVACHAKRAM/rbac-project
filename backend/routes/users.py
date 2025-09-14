from flask import Blueprint, request
from models import User, users_db
from utils.jwt_handler import generate_token

users_bp = Blueprint('users', __name__)

@users_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    user = User(data['email'], data['password'], data['role'])
    users_db.append(user)
    return {'message': 'User registered successfully'}

@users_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    for user in users_db:
        if user.email == data['email'] and user.check_password(data['password']):
            token = generate_token(user.id, user.role)
            return {'token': token}
    return {'error': 'Invalid credentials'}, 401
