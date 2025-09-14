import jwt
from flask import request
from functools import wraps

SECRET_KEY = 'your_secret_key'

def generate_token(user_id, role):
    payload = {'user_id': user_id, 'role': role}
    return jwt.encode(payload, SECRET_KEY, algorithm='HS256')

def verify_token(token):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
    except jwt.ExpiredSignatureError:
        return None

def role_required(allowed_roles):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            token = request.headers.get('Authorization', '').replace('Bearer ', '')
            data = verify_token(token)
            if not data or data['role'] not in allowed_roles:
                return {'error': 'Unauthorized'}, 403
            return f(*args, **kwargs)
        return wrapper
    return decorator
