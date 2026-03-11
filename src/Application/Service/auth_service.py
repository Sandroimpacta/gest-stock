# # src/Application/Service/auth_service.py


# import bcrypt

# from src.Infrastructure.Model.user import User
# from src.Infrastructure.Model.refresh_token import RefreshToken

# from src.config.jwt_config import (
#     generate_access_token,
#     generate_refresh_token,
#     decode_token
# )

# from src.config.data_base import db


# class AuthService:

#     @staticmethod
#     def login(email, senha):

#         user = User.query.filter_by(email=email).first()

#         if not user:
#             raise Exception("Usuário não encontrado")

#         if user.status != "ATIVO":
#             raise Exception("Conta não ativada")

#         senha_valida = bcrypt.checkpw(
#             senha.encode(),
#             user.senha.encode()
#         )

#         if not senha_valida:
#             raise Exception("Senha inválida")

#         access_token = generate_access_token(user.id)
#         refresh_token = generate_refresh_token(user.id)

#         token_db = RefreshToken(
#             seller_id=user.id,
#             token=refresh_token
#         )

#         db.session.add(token_db)
#         db.session.commit()

#         return {
#             "access_token": access_token,
#             "refresh_token": refresh_token
#         }

#     @staticmethod
#     def refresh(refresh_token):

#         token_db = RefreshToken.query.filter_by(token=refresh_token).first()

#         if not token_db:
#             raise Exception("Refresh token inválido")

#         payload = decode_token(refresh_token)

#         new_access_token = generate_access_token(payload["user_id"])

#         return {
#             "access_token": new_access_token
#         }




# ==================================================



# src/Application/Service/auth_service.py

from src.Infrastructure.Model.user import User
from src.config.jwt_config import generate_token


class AuthService:

    @staticmethod
    def login(email, password):

        user = User.query.filter_by(
            email=email
        ).first()

        if not user:
            return None

        if user.password != password:
            return None

        if user.status != "ATIVO":
            return None

        token = generate_token(user)

        return token
    