from flask import Flask, send_from_directory, render_template
from config import Config
from extensions import db, login_manager
from models import User
from auth import auth_bp
from Oppurtunity import op_bp
from flask_cors import CORS
import os


app = Flask(__name__, static_folder='.', static_url_path='')
app.config.from_object(Config)

db.init_app(app)
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

CORS(app, supports_credentials=True)


app.register_blueprint(auth_bp, url_prefix='/api')
app.register_blueprint(op_bp, url_prefix='/api')

@app.route('/')
def index():
    return send_from_directory('.', 'admin.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run()