from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

app = Flask(__name__)
app.secret_key ='JNDHJBFHVYV((Ll;N(^&^D%$^$^^$$'
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:Votrongtu10%40@localhost/saledb?charset=utf8mb4"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = True
app.config["PAGE_SIZE"] = 4

db = SQLAlchemy(app=app)
login = LoginManager(app=app)