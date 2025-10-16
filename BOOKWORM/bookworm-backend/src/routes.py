from flask import jsonify
from models import Novel

@app.route('/')
def home():
    return jsonify({"message": "Welcome to BOOKWORM API!"})

@app.route('/novels')
def get_novels():
    novels = Novel.query.all()
    return jsonify([
        {"id": n.id, "title": n.title, "author": n.author, "description": n.description}
        for n in novels
    ])