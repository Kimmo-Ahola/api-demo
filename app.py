import os
from dotenv import load_dotenv
from flask_migrate import Migrate

from models.fruit import Fruit
from models.person import Person

load_dotenv()
from database import db
from flask import Flask, jsonify
from routes.api.person import person_bp
from routes.api.fruit import fruit_bp

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
db.init_app(app)
migrate = Migrate(app, db)
app.register_blueprint(person_bp)
app.register_blueprint(fruit_bp)

if __name__ == "__main__":
    from seeding import seed_fruits, seed_persons

    with app.app_context():
        if db.session.query(Person).count() == 0:
            seed_persons(db, 20)
        if db.session.query(Fruit).count() == 0:
            seed_fruits(db, 20)
    app.run()

