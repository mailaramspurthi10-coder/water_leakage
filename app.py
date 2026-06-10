import os
from flask import Flask, render_template, request

from models.report import db, Report
from routes.report_routes import report_bp

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    os.urandom(24)
)

app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
    "DATABASE_URL",
    "sqlite:///reports.db",
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(report_bp)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "admin123":
            return render_template("dashboard.html")

        return "Invalid Username or Password"

    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/report")
def report():
    return render_template("report_issue.html")


@app.route("/track", methods=["GET", "POST"])
def track():

    report = None

    if request.method == "POST":

        report_id = request.form.get("report_id")

        report = Report.query.filter_by(
            report_id=report_id
        ).first()

    return render_template(
        "track_status.html",
        report=report
    )


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)