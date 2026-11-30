from flask import Flask
from routes.dashboard import dashboard_bp


def create_app():

    app = Flask(__name__)

    app.config["MAX_CONTENT_LENGTH"] = 200 * 1024 * 1024

    app.register_blueprint(
        dashboard_bp
    )

    return app


app = create_app()

if __name__ == "__main__":

    app.run(
        debug=True
    )