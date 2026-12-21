import os
from pathlib import Path
from flask import Flask

from app.database import init_db, close_db


def create_app(test_config=None):

    BASE_DIR = Path(__file__).resolve().parent.parent

    app = Flask(
        __name__,
        template_folder=str(BASE_DIR / "templates"),
        static_folder=str(BASE_DIR / "static"),
        instance_relative_config=True
    )

    app.config.from_mapping(
        SECRET_KEY="dev-secret-key-change-later",
        DATABASE=os.path.join(app.instance_path, "tasks.db")
    )

    if test_config:
        app.config.update(test_config)

    os.makedirs(app.instance_path, exist_ok=True)

    from app.routes import tasks
    app.register_blueprint(tasks)

    app.teardown_appcontext(close_db)

    with app.app_context():
        init_db()

    return app
