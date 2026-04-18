from app.database import db

user_task=db.Table('user_tasks',
                        db.Column('user_id',db.Integer,db.ForeignKey('users.id')),
                        db.Column('task_id',db.Integer,db.ForeignKey('tasks.id'))
                        )

user_category=db.Table('user_categories',
                        db.Column('user_id',db.Integer,db.ForeignKey('users.id')),
                        db.Column('category_id',db.Integer,db.ForeignKey('categories.id'))
                        )
