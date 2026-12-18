import os
import secrets

from flask import Flask

from backend.database import create_table
from backend.employee_routes import employee_bp


def create_app():
    app = Flask(
        __name__,
        template_folder="frontend/pages",
        static_folder="frontend",
        static_url_path="/static",
    )
    app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)
    app.register_blueprint(employee_bp)
    create_table()
    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
