from functools import wraps

from flask import jsonify, request

from app.utils.token import verify_token


def auth_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        token = request.headers.get("Authorization", "").split(" ")[-1]

        user = verify_token(token)
        if not user:
            return jsonify({"error": "unauthorized"}), 401

        return f(user, *args, **kwargs)

    return wrapper
