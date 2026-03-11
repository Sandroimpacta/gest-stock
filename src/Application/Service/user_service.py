import bcrypt
import random

from src.Domain.user import UserDomain
from src.Infrastructure.Model.user import User
from src.config.data_base import db 
from src.Infrastructure.http.whats_app import TwilioService


class UserService:
    @staticmethod
    def create_user(name, cnpj, email, celular, password, status="INATIVO"):

        # Criptografar senha
        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        # Gerar código 4 dígitos
        codigo = str(random.randint(1000, 9999))

        # Criar usuário no banco
        user = User(
            name=name, 
            cnpj=cnpj,
            email=email, 
            celular=celular,
            password=password_hash, 
            codigo=codigo,
            status=status
        )

        db.session.add(user)
        db.session.commit()

        # Enviar código via WhatsApp
        twilio = TwilioService()
        twilio.send_whatsapp(
            phone=celular,
            message=f"Seu código de ativação é: {codigo}"
        )

        return UserDomain(
            user.id, 
            user.name, 
            user.cnpj, 
            user.email, 
            user.celular, 
            user.password, 
            user.status, 
            user.codigo
        )

    @staticmethod
    def activate_user(celular, codigo):

        user = User.query.filter_by(celular=celular).first()

        if not user:
            return None

        if user.codigo == codigo:
            user.status = "ATIVO"
            db.session.commit()
            return user

        return None