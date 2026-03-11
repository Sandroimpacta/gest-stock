from flask import request
from src.config.jwt_config import decode_token


def jwt_required(func):

    def wrapper(*args, **kwargs):

        token = request.headers.get("Authorization")

        if not token:
            raise Exception("Token não informado")

        token = token.split(" ")[1]

        decode_token(token)

        return func(*args, **kwargs)

    return wrapper