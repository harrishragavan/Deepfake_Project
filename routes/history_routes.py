import os
from flask import Blueprint, render_template, request, redirect, url_for, session, jsonify, send_file
from database import get_user_predictions, get_prediction_by_id
from config import TEMP_FOLDER

history_bp = Blueprint("history", __name__)


def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return decorated


@history_bp.route("/history")
@login_required
def history_page():
    predictions = get_user_predictions(session["user_id"])
    records = [dict(p) for p in predictions]
    return render_template("history.html", predictions=records, user_name=session.get("user_name"))


@history_bp.route("/download/report/history/<path:report_path>")
@login_required
def download_history_report(report_path):
    full_path = os.path.join(os.path.dirname(TEMP_FOLDER), report_path)
    if not os.path.exists(full_path):
        return jsonify({"error": "Report not found"}), 404
    return send_file(full_path, as_attachment=True, download_name="deepfake_report.pdf")