from helpers.application import app
from helpers.cors import cors
from helpers.api import api
from helpers.database import db

import os

db_user = os.getenv("POSTGRES_USER", "postgres")
db_password = os.getenv("POSTGRES_PASSWORD", "123456")
db_host = os.getenv("POSTGRES_HOST", "db")   # nome do serviço no docker
db_port = os.getenv("POSTGRES_PORT", "5432")
db_name = os.getenv("POSTGRES_DB", "db_seupet")

app.config["SQLALCHEMY_DATABASE_URI"] = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
# app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://postgres:123456@localhost:5434/db_seupet"

cors.init_app(app)
api.init_app(app)
db.init_app(app)

with app.app_context():
    db.create_all()