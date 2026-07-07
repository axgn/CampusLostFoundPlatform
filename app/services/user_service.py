from app.extensions import db
from app.models.user import User


def get_profile(user_id):
    user = db.session.query(User).filter_by(id=user_id).first()
    if not user:
        return {"code": 10001, "message": "用户不存在"}

    return {
        "code": 10000,
        "data": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            " created_at": user.created_at,
            "last_login": user.last_login,
            "is_banned": user.is_banned,
            "is_verified": user.is_verified,
        },
    }
