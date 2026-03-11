# # src/config/jwt_config.py

# import jwt
# from datetime import datetime, timedelta

# SECRET = "super-secret-key"


# def generate_access_token(user_id):

#     payload = {
#         "user_id": user_id,
#         "exp": datetime.utcnow() + timedelta(minutes=15)
#     }

#     return jwt.encode(payload, SECRET, algorithm="HS256")


# def generate_refresh_token(user_id):

#     payload = {
#         "user_id": user_id,
#         "exp": datetime.utcnow() + timedelta(days=7)
#     }

#     return jwt.encode(payload, SECRET, algorithm="HS256")


# def decode_token(token):
#     return jwt.decode(token, SECRET, algorithms=["HS256"])






















# ==============================================================





import jwt
import datetime
from functools import wraps
from flask import request, jsonify
from src.Infrastructure.Model.user import User

SECRET_KEY = "123456789"


def generate_token(user):

    payload = {
        "user_id": user.id,
        "email": user.email,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=24)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    return token


def token_required(f):

    @wraps(f)
    def decorated(*args, **kwargs):

        token = None

        if "Authorization" in request.headers:

            bearer = request.headers["Authorization"]

            token = bearer.split(" ")[1]

        if not token:
            return jsonify({"erro": "Token ausente"}), 401

        try:

            data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])

            user = User.query.get(data["user_id"])

        except Exception:

            return jsonify({"erro": "Token inválido"}), 401

        return f(user, *args, **kwargs)

    return decorated
