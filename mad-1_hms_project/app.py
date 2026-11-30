import os
from flask import Flask
from models import db, init_db
from controller import main

app = Flask(__name__)
app.secret_key = "simple-secret-key"

os.makedirs("instance", exist_ok=True)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///hms.sqlite3"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    init_db()

app.register_blueprint(main)

if __name__ == "__main__":
    app.run(debug=True)
