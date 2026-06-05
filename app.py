<<<<<<< HEAD
from flask import Flask
from models.report import db
from routes.report_routes import report_bp

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///reports.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(report_bp)

@app.route("/")
def home():
    return "Water Leakage Complaint System is Running!"

with app.app_context():
    db.create_all()

if __name__ == "__main__":
=======
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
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

        print(request.form)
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

if __name__ == '__main__':
>>>>>>> ebb2c14c8c8baf9778856e6ba9c0e878a6c7a4e4
    app.run(debug=True)