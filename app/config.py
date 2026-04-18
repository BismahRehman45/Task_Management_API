
from flask import Flask
from flask_sqlalchemy import SQLAlchemy 


class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///users.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY='secret-key'
    JWT_ACCESS_TOKEN_EXPIRES=3600  # 1 hour


