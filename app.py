# Entry point of the Flask app
from routes.user_routes import user_bp
from flask import Flask
import os
from db.database import init_db
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
init_db()
app.register_blueprint(user_bp)

@app.route('/')
def home():
    return "User Management System - Refactored"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5009)), debug=True)
