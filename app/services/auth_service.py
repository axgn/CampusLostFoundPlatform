from app.extensions import db
from app.models.user import User
from app.utils.email import send_email
from app.utils.token import generate_email_token, generate_token, verify_email_token


def register(username, email, password):
    if User.query.filter_by(username=username).first():
        return {"code": 10003, "message": "用户名已存在"}

    if User.query.filter_by(email=email).first():
        return {"code": 10004, "message": "邮箱已被注册"}

    user = User(username=username, email=email)
    user.set_password_hash(password)

    db.session.add(user)
    db.session.commit()

    token = generate_email_token(email)
    link = f"http://localhost:20455/verify?token={token}"

    send_email(
        subject="邮箱验证",
        recipients=[email],
        body=f"请点击以下链接验证您的邮箱: {link}",
        html=f"<p>请点击以下链接验证您的邮箱: <a href='{link}'>验证邮箱</a></p>",
    )

    return {"code": 10000, "message": "注册成功 请验证邮箱"}


def login(username, password):
    user = User.query.filter_by(username=username).first()

    if user is None:
        return {"code": 10001, "message": "用户名不存在"}

    if user.is_banned:
        return {"code": 10002, "message": "用户已被封禁"}

    if not user.check_password(password):
        return {"code": 10003, "message": "密码错误"}

    if not user.is_verified:
        return {"code": 10006, "message": "邮箱未验证"}

    user.last_login = db.func.now()
    db.session.commit()

    token = generate_token(user.id)

    return {"code": 10000, "message": "登录成功", "token": token}


def verify(token):

    email = verify_email_token(token)

    if not email:
        return {"code": 10005, "message": "无效或过期的token"}

    user = User.query.filter_by(email=email).first()

    if not user:
        return {"code": 10005, "message": "无效或过期的token"}

    user.is_verified = True
    db.session.commit()

    return {"code": 10000, "message": "验证成功"}


def logout():

    pass
