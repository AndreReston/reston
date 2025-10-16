from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from flask_cors import CORS
import os

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__, static_folder="static")
    # Database configuration
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, '../instance/app.db')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///site.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)

    # Import and register blueprints here
    from routes.novel_routes import novel_bp
    app.register_blueprint(novel_bp)

    from flask import render_template
    @app.route('/')
    def home():
        return render_template('main.html')

    # Add routes for all HTML templates
    html_pages = [
        'action.html', 'adventure.html', 'b1chap1.html', 'b1chap2.html', 'b2chap1.html', 'b2chap2.html',
        'b3chap1.html', 'b3chap2.html', 'b4chap1.html', 'b4chap2.html', 'b5chap1.html', 'b5chap2.html',
        'b6chap1.html', 'b6chap2.html', 'b7chap1.html', 'b7chap2.html', 'b8chap1.html', 'b8chap2.html',
        'book1.html', 'book2.html', 'book3.html', 'book4.html', 'book5.html', 'book6.html', 'book7.html', 'book8.html',
        'categories.html', 'comedy.html', 'confirmation.html', 'contact.html', 'fantasy.html', 'forgot.html',
        'index.html', 'login.html', 'main.html', 'mystery.html', 'notice.html', 'popular.html', 'privacy.html',
        'romance.html', 'search.html', 'service.html', 'signup.html'
    ]
    for page in html_pages:
        route = '/' + page
        endpoint = page.replace('.html', '')
        app.add_url_rule(route, endpoint, lambda p=page: render_template(p))
    return app

# Only run the server if this file is executed directly
if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
from models import User

@app.route('/add_user')
def add_user():
    user = User(username='john_doe', email='john@example.com')
    db.session.add(user)
    db.session.commit()
    return 'User added!'