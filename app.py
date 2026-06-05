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
    app.run(debug=True)