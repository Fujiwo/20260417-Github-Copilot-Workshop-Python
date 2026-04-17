from flask import Flask

from .routes.web import web_bp


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY="dev",
        TESTING=False,
    )

    if test_config:
        app.config.update(test_config)

    app.register_blueprint(web_bp)

    return app
