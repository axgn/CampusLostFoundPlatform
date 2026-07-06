from flask import Blueprint, jsonify

from app.middleware.auth import auth_required

user_bp = Blueprint("user", __name__)


@user_bp.route("/profile", methods=["GET"])
@auth_required
def profile(user):
    return jsonify({"user_id": user["user_id"]})
