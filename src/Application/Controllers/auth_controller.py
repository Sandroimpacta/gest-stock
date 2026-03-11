# from flask import request, jsonify
# from src.Application.Service.auth_service import AuthService


# class AuthController:

#     @staticmethod
#     def login():

#         data = request.json

#         tokens = AuthService.login(
#             data["email"],
#             data["senha"]
#         )

#         return jsonify(tokens)

#     @staticmethod
#     def refresh():

#         data = request.json

#         token = AuthService.refresh(data["refresh_token"])

#         return jsonify(token)
    



# ===================================================


from flask import request, jsonify
from src.Application.Service.auth_service import AuthService


class AuthController:

    @staticmethod
    def login():

        data = request.json

        token = AuthService.login(
            data["email"],
            data["password"]
        )

        if not token:
            return jsonify({"erro": "credenciais invalidas"}), 401

        return jsonify({
            "token": token
        })