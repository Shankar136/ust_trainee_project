from flask import Flask
from api.routes.trainees import trainees_bp

app = Flask(__name__)
app.register_blueprint(trainees_bp, url_prefix="/api/v1/trainees")

if __name__ == "__main__":
    app.run()
