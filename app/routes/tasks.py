from flask import Blueprint, request, jsonify
from app.models.task import Task
from app.database import db
from app.utils.decorators import login_required
from app.utils.validators import nonemptystring, correctdatatype
from app.models.category import Category
from marshmallow import ValidationError


task = Blueprint('tasks', __name__, url_prefix='/task')

#===================================
#------Create task route -------
#===================================
@task.route('/tasks', methods=['POST'])
@login_required
def create_task(user):
    
    # Get data from user 
    try:
       data = correctdatatype.load(request.get_json())

       title = data.get('title')
       description = data.get('description')
       priority = data.get('priority')
       due_date= data.get('due_date') 
       user_id=user.id
       category_id= data.get('category_id')
       status= data.get('status')
    except ValidationError as e:
        return jsonify({"error":e.messages})

    # if task title already create by user than show message
    task = Task.query.filter_by(title=title, user_id=user_id).first()
    if task: 
        return jsonify({"message": "Task Title already exist"})
     
     # check category id give by user not then check that category created by user or not
    if category_id != None:
        existing_category = Category.query.filter_by(id=category_id,user_id=user_id).first()
        if existing_category is None:
           return jsonify({'error': f'Category {existing_category}cannot exist by the user '}), 500

        # Create a new task for the user with the provided details
    new_task = Task(title=title,description=description, priority=priority, due_date=due_date, user_id=user_id,category_id=category_id,status=status)
    db.session.add(new_task)
    db.session.commit()
    
    return jsonify({"message": "Task created successfully",
                    "task": new_task.to_dict()}), 201
     
       
#===================================
#------Update Task route -------
#===================================
@task.route('/tasks/<int:task_id>', methods=['PUT'])
@login_required
def update_task(user,task_id):

    # Get data from user 
    try:
      data = correctdatatype.load(request.get_json())

      title = data.get('title')
      description = data.get('description')
      priority = data.get('priority')
      due_date= data.get('due_date')
      category_id= data.get('category_id')
      user_id = user.id
    except ValidationError as e:
        return jsonify({"error":e.messages})
    
     # check task_id 
    tasks= Task.query.filter_by(id=task_id, user_id=user_id).first()
    if not tasks:
        return jsonify({"message": "Task not found"}), 404
     # if task title already create by user than show message
    task = Task.query.filter_by(title=title, user_id=user_id).first()
    if task :
        return jsonify({"message": "Task Title already exist"})
    
    # check category id give by user not then check that category created by user or not
    if category_id:
        existing_category = Category.query.filter_by(id=category_id, user_id=user_id).first()
        if existing_category is  None:
            return jsonify({"error":f"this category can't exist by this user"}), 201

    # update task data given by user 
    if title :
      tasks.title = title
    if description:
      tasks.description = description
    if priority :
       tasks.priority = priority
    if due_date :
       tasks.due_date = due_date
    if category_id :
       tasks.category_id=category_id
    db.session.commit()
    return jsonify({"message": "Task updated successfully",
                                 "task":tasks.to_dict()}), 201
           

#===============================
#------Get Task By Name -------
#===============================
@task.route('/tasks', methods=['GET'])
@login_required 
def get_task_by_name(user):
    task = request.args.get('titleb v')
    user_id = user.id
    
    # filter task name
    if task:
      tasks = Task.query.filter_by(title=task, user_id=user_id).all()
      if not task:
         return jsonify({"message": "Task not found"}), 404

      # return tasks
      return jsonify({
         "message": "Task retrieved successfully",
         "task": [task.to_dict() for task in tasks]}), 200

    else:
        tasks = Task.query.filter_by(user_id=user_id).all()
        return jsonify({
        "message": "Tasks retrieved successfully",
        "tasks": [task.to_dict() for task in tasks]
    }), 200


#=============================
#------Get Task By Id -------
#=============================
@task.route('/tasks/<int:task_id>', methods=['GET'])
@login_required
def get_task_by_id(user,task_id):

    user_id = user.id
    
    # filter task id
    tasks = Task.query.filter_by(id=task_id, user_id=user_id).first()
    if not tasks:
        return jsonify({"message": "No tasks found"}), 404
    
     # return tasks
    return jsonify({
        "message": "Task retrieved successfully",
        "task": tasks.to_dict()}), 200



#===================================
#------Delete Task route -------
#===================================
@task.route('/tasks/<int:task_id>', methods=['DELETE'])
@login_required
def delete_task(user,task_id):

    user_id = user.id
    
    # filter task id 
    task = Task.query.filter_by(id=task_id, user_id=user_id).first()
    if not task:
        return jsonify({"message": "Task not found"}), 404

    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": "Task deleted successfully"}), 200









    