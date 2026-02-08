from flask import Flask
from .config import Config
from .database import dbSession
from .services import bp as services

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.register_blueprint(services)

    @app.teardown_appcontext
    def shutdown_session(exception=None):
        dbSession.remove()

    return app



    