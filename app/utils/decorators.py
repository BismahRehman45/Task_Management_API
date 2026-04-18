from functools import wraps
from flask_jwt_extended import  jwt_required, get_jwt_identity 
from app.models import user
from app.models.user import User
from app.models.task import Task
from flask import jsonify
# decorator to protect routes that require authentication
def login_required(func):
    @jwt_required()
    @wraps(func)
    def wrapper(*args, **kwargs):
        user_id = get_jwt_identity()
        user = User.query.get(user_id)  
        if not user:
            return jsonify({'error': 'User not found'}), 404  
        return func(user,*args, **kwargs)
    return wrapper

def admin_required(func):
    @login_required
    @wraps(func)
    def wrapper(*args, **kwargs):
        user_id = get_jwt_identity()
        user = User.query.get(user_id)  
        if not user:
            return jsonify({'error': 'User not found'}), 404  
        if not user.role or user.role != 'admin':
                return jsonify({'error': 'Access denied'}), 403
        return func(user,*args, **kwargs)
    return wrapper
        