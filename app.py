from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

from routes.students import students_bp
from routes.send_messages import send_messages_bp
from routes.templates import templates_bp
from routes.mock_n8n import mock_n8n_bp

app = Flask(__name__)
load_dotenv()

CORS(app)

app.register_blueprint(students_bp)
app.register_blueprint(send_messages_bp)
app.register_blueprint(templates_bp)
app.register_blueprint(mock_n8n_bp)


if __name__ == "__main__":
    app.run(debug=True)
