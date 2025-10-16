from flask import Blueprint, jsonify
from models import Novel

novel_bp = Blueprint('novel_bp', __name__)

@novel_bp.route('/novels')
def get_novels():
    novels = Novel.query.all()
    return jsonify([
        {"id": n.id, "title": n.title, "author": n.author, "description": n.description}
        for n in novels
    ])