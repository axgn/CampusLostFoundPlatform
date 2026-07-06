import datetime

import jwt
from itsdangerous import URLSafeTimedSerializer

SECRET_KEY = "secret-key"
serializer = URLSafeTimedSerializer(SECRET_KEY)


def generate_token(user_id):
    payload = {"user_id": user_id, "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=2)}

    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token


def verify_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload  # valid
    except jwt.ExpiredSignatureError:
        return None  # 过期
    except jwt.InvalidTokenError:
        return None  # 无效


def generate_email_token(email):
    token = serializer.dumps(email, salt="email-confirmation-salt")
    return token


def verify_email_token(token, max_age=3600):
    return serializer.loads(token, salt="email-confirm", max_age=max_age)
