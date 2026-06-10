from flask import Blueprint, request, jsonify, render_template
from models.report import Report, db
from utils.image_handler import save_image

report_bp = Blueprint("report_bp", __name__)


@report_bp.route("/report", methods=["POST"])
def submit_report():

    image_path = None

    if "image" in request.files:
        image_path = save_image(request.files["image"])

    report = Report(
        user_id="test_user",  # Temporary user ID
        location=request.form.get("location"),
        description=request.form.get("description"),
        image=image_path
    )

    db.session.add(report)
    db.session.commit()

    return render_template(
        "success.html",
        report_id=report.report_id,
        status=report.status
    )


@report_bp.route("/my_reports/<user_id>", methods=["GET"])
def my_reports(user_id):

    reports = Report.query.filter_by(user_id=user_id).all()

    return jsonify([
        report.to_dict()
        for report in reports
    ])


@report_bp.route("/update_report/<report_id>", methods=["PUT"])
def update_report(report_id):

    report = Report.query.get(report_id)

    if not report:
        return jsonify({"message": "Report not found"}), 404

    report.status = request.json.get("status")

    db.session.commit()

    return jsonify({
        "message": "Report updated successfully",
        "report": report.to_dict()
    })