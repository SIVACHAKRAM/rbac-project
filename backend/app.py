from flask import Flask
from flask_cors import CORS

from routes.users import users_bp
from routes.jobs import jobs_bp
from routes.candidates import candidates_bp

app = Flask(__name__)
CORS(app)  # 👈 This enables CORS so your frontend can talk to the backend

app.config['SECRET_KEY'] = 'your_secret_key'

# Register Blueprints
app.register_blueprint(users_bp)
app.register_blueprint(jobs_bp)
app.register_blueprint(candidates_bp)

if __name__ == '__main__':
    app.run(debug=True)
