from flask import Blueprint, jsonify, request

from app.schemas.auth import LoginSchema, RegisterSchema
from app.services import auth_service

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()

    data = RegisterSchema(**data)

    result = auth_service.register(data.username, data.email, data.password)

    return jsonify(result), 200 if result["code"] == 10000 else 400


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    data = LoginSchema(**data)

    result = auth_service.login(data.username, data.password)

    return jsonify(result), 200 if result["code"] == 10000 else 401


@auth_bp.route("/logout", methods=["POST"])
def logout():

    return jsonify({"message": "成功退出登录"}), 200


@auth_bp.route("/verify")
def verify():
    token = request.args.get("token")

    result = auth_service.verify(token)

    if result["code"] != 10000:
        return jsonify(result), 400

    return jsonify(result), 200
