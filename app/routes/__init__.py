from flask import  Blueprint

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

task = Blueprint('tasks', __name__, url_prefix='/tasks')
category = Blueprint('categories', __name__, url_prefix='/categories')
