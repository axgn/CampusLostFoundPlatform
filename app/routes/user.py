from flask import Blueprint, jsonify

from app.middleware.auth import auth_required
from app.services.user_service import get_profile

user_bp = Blueprint("user", __name__)


@user_bp.route("/profile", methods=["GET"])
@auth_required
def profile(user):
    result = get_profile(user["user_id"])
    return jsonify(result), 200 if result["code"] == 10000 else 404
