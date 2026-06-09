import os
from flask import Flask, render_template, request

from models.report import db
from routes.report_routes import report_bp

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", os.urandom(24))
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
    "DATABASE_URL",
    "sqlite:///reports.db",
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(report_bp)

@app.route("/")
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/report', methods=['GET', 'POST'])
def report():
    if request.method == 'POST':
        name = request.form.get('name')
        phone = request.form.get('phone')
        location = request.form.get('location')
        description = request.form.get('description')

        print(name)
        print(phone)
        print(location)
        print(description)

        return "Complaint Submitted Successfully"

    return render_template('report_issue.html')

@app.route('/track')
def track():
    return render_template('track_status.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)