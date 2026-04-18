from flask import Blueprint, request, jsonify, redirect, url_for
from app.models.user import User
from app.database import db
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash
from app.utils.validators import correctdatatype
from app.utils.decorators import login_required, admin_required
from marshmallow import ValidationError
from app.error_handling import InvalidUserName, InvalidEmail, InvalidPassword, UserAlreadyExists, EmailAlreadyRegistered 
from app.error_handling import SameUsername, SameEmail, SamePassword, Unauthorized



auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


#============================
#----Login route -----------
#============================

# login route to authenticate user and return JWT token
@auth_bp.route('/login', methods=['POST'])
def login():

    try:
        data = correctdatatype.load(request.get_json())  # validate input using Marshmallow schema
        username = data.get('username') 
        password = data.get('password')
        email = data.get('email')
    except ValidationError as err:
        return jsonify(err.messages), 400
    
    try:
     # filter_by '(Table.column==value)'  or (column=value)  
     #  recommend way filter_by(column=value)
       user = User.query.filter_by(username=username).first()  
       email_user = User.query.filter_by(email=email).first()

       if not user:
        raise InvalidUserName("Invalid username")
       # check if email belongs to the user with the given username
       if not email_user or email_user.username != username:
        raise InvalidEmail("Invalid email for the given username")
       # check if user exists and password is correct
       if not user or not check_password_hash(user.password_hash, password):
        raise InvalidPassword("Invalid password")

       
    except (InvalidUserName, InvalidEmail, InvalidPassword) as err:
        return jsonify({"error": str(err)}), 401

    
    # create JWT token with user id as identity
    access_token = create_access_token(identity=str(user.id))

# return the token in the response
    return jsonify({"access_token": access_token}), 200




#============================
#------Register route--------
#============================
# register route to create a new user account
@auth_bp.route('/register', methods=['POST'])
def register():
    
    try:
        #   get user input from request body
        data = correctdatatype.load(request.get_json())  # validate input using Marshmallow schema
        username = data.get('username') 
        password = data.get('password')
        email = data.get('email')
        role = data.get('role', 'user')  # default role is 'user' if not provided
    except ValidationError as err:
        return jsonify(err.messages), 400

    try:
      # check if username or email already exists in the database
      if User.query.filter_by(username=username).first():
          raise UserAlreadyExists("Username already exists")

      # check if email already exists in the database  
      if User.query.filter_by(email=email).first():
            raise EmailAlreadyRegistered("Email already registered") 
    except (UserAlreadyExists, EmailAlreadyRegistered) as err:
        return jsonify({"error": str(err)}), 400 
    
    hashed_password=generate_password_hash(password)

     # create new user and save to database
    new_user = User(username=username, password_hash=hashed_password, email=email, role=role)
    db.session.add(new_user)
    db.session.commit()
    
     # return success message
    return jsonify({"message": "User registered successfully"}), 201



#============================
#------Profile route---------
#============================
#  protected route to get user profile information, requires valid JWT token
@auth_bp.route('/profile', methods=['GET'])
@login_required
def profile(user):
    
    user = User.query.get(user.id) # create object

     # return user profile
    return jsonify({
        "username": user.username,
        "email": user.email,
        "role": user.role,
        "id": user.id,
    })



#===================================
#------Update profile route -------
#===================================
# protected route to update user profile information, requires valid JWT token
@auth_bp.route('/profile', methods=['PUT'])
@login_required
def update_profile(user):
   
    user = User.query.get(user.id) 
    try:
    # get updated data from request body
       data = correctdatatype.load(request.get_json())  # validate input using Marshmallow schema
       new_username = data.get('username') 
       new_email = data.get('email')
       new_password = data.get('password')
    except ValidationError as err:
        return jsonify(err.messages), 400
    

    try:
        # validate input and check for uniqueness if username or email is being updated
        if new_username:
            if new_username == user.username:
                 raise SameUsername("Username is the same as the current username")
            if User.query.filter_by(username=new_username).first():
                 raise UserAlreadyExists("Username already exists")
            user.username = new_username

        if new_email:
            if new_email == user.email:
                 raise SameEmail("Email is the same as the current email")
            if User.query.filter_by(email=new_email).first():
                raise EmailAlreadyRegistered("Email already registered")
            user.email = new_email

        if new_password:
             user.password_hash = generate_password_hash(new_password)

    except (UserAlreadyExists, EmailAlreadyRegistered, SameUsername, SameEmail) as err:
        return jsonify({"error": str(err)}), 400
    
    db.session.commit() # commit and show update profile
    return jsonify({"message": "Profile updated successfully",
                    "username": user.username,
                    "email": user.email,
                    "role": user.role,
                    "id": user.id}), 200

#===================================
#------Delete profile route -------
#===================================
@auth_bp.route('/profile', methods=['DELETE'])
@login_required
def delete_profile(user):

    user = User.query.get(user.id) 
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "Profile deleted successfully"})


#===================================
#-----Get all profile By admin------
#===================================
@auth_bp.route('/users', methods=['GET'])
@admin_required
def get_users(user):
    users = User.query.all()
    return jsonify([u.to_dict() for u in users]), 200

