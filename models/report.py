from flask_sqlalchemy import SQLAlchemy
import uuid

db = SQLAlchemy()

class Report(db.Model):
    __tablename__ = "reports"

    report_id = db.Column(
        db.String(50),
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    user_id = db.Column(db.String(50), nullable=False)
    location = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    image = db.Column(db.String(255))
    status = db.Column(db.String(50), default="Pending")

    def to_dict(self):
        return {
            "report_id": self.report_id,
            "user_id": self.user_id,
            "location": self.location,
            "description": self.description,
            "image": self.image,
            "status": self.status
        }