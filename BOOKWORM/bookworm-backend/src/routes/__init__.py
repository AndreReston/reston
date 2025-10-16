from flask import Blueprint

# Create a blueprint for the routes
main = Blueprint('main', __name__)

# Import route handlers
from .novel_routes import *

# Register the blueprint with the Flask app in app.py
# app.register_blueprint(main)