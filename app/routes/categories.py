from app.database import db
from app.models.category import Category
from flask import Blueprint, request, jsonify
from app.utils.decorators import login_required
from app.utils.validators import nonemptystring,correctdatatype
from marshmallow import ValidationError
from app.models.task import Task


category= Blueprint('categories', __name__, url_prefix='/category')

@category.route('/')
def hello():
    return "Hello from categories route"


#===================================
#------Create Category route -------
#===================================
@category.route('/categories', methods=['POST'])
@login_required
def create_category(user):

    try:
       data = correctdatatype.load(request.get_json())
       category_name = data.get('category_name')
       user_id = user.id
    except ValidationError as err:
        return jsonify(err.messages), 400
    
    # check task ame is existing or not
    try:
          existing_category = Category.query.filter_by(category_name=category_name, user_id=user_id).first()
          if existing_category:
               return jsonify({'error': 'Category with the same name already exists'}), 400
    except Exception as err:
          return jsonify({'error': 'An error occurred while checking for existing category'}), 500

    # create category 
    new_category = Category(category_name=category_name, user_id=user_id)
    db.session.add(new_category)
    db.session.commit()

    return jsonify(new_category.to_dict()), 201


#===================================
#------Update Category route -------
#===================================
@category.route('/categories/<int:id>', methods=['PUT'])
@login_required
def update_category(user,id):

    try:
      data = request.get_json()
      category_name  = data.get('category_name')
      user_id = user.id
    except ValidationError as err:
        return jsonify(err.messages), 400

    # filter category
    category = Category.query.filter_by(id=id, user_id=user_id).first()
    if not category:
        return jsonify({'error': 'Category not found'}), 404
    
    # check category name already exist or not
    existing_category = Category.query.filter_by(category_name=category_name, user_id=user_id).first()
    if existing_category:
               return jsonify({'error': 'Category with the same name already exists'}), 400
    
    # update category name
    category.category_name  = category_name 
    db.session.commit()
    return jsonify(category.to_dict()), 200


#===================================
#------Get all Categories route -------
#===================================
@category.route('/categories', methods=['GET'])
@login_required
def get_categories(user):
    user_id = user.id

    # check user category
    categories = Category.query.filter_by(user_id=user_id).all()
    # store all category by user
    categories_list = [category.to_dict() for category in categories]
    return jsonify(categories_list), 200


#===================================
#------Get all Category By ID ------
#===================================
@category.route('/categories/<int:category_id>', methods=['GET'])
@login_required
def get_category_by_id(user,category_id):

    
    user_id = user.id

    # filter user category_id
    category = Category.query.filter_by(id=category_id, user_id=user_id).first()
    if not category:
        return jsonify({'error': 'Category not found'}), 404
    return jsonify(category.to_dict()), 200


#====================================
#------Get all Task in Category------
#====================================
@category.route('/getcategorytask/<category_id>/tasks', methods=['GET'])
@login_required
def get_category_tasks(user,category_id):

   
    user_id = user.id

    # filter user category_id
    category = Category.query.filter_by(id=category_id, user_id=user_id).first()
    if not category:
        return jsonify({'error': 'Category not found'}), 404
    
    # all task in this category
    tasks = category.tasks
    tasks_list = [task.to_dict() for task in tasks]
    return jsonify(tasks_list), 200

#===================================
#------Delete Category Route -------
#===================================
@category.route('/categories/<int:category_id>', methods=['DELETE'])
@login_required
def delete_category(user,category_id):

    
    user_id = user.id
    
    # filter user category_id
    category = Category.query.filter_by(id=category_id, user_id=user_id).first()
    if not category:
        return jsonify({'error': 'Category not found'}), 404

    # delete category
    db.session.delete(category)
    db.session.commit()
    return jsonify({'message': 'Category deleted successfully'}), 200





