from flask import request, jsonify, make_response
from src.Application.Service.user_service import UserService

class UserController:
    @staticmethod
    def register_user():
        try:
            data = request.get_json()
            
            # Validação simples
            campos_obrigatorios = ["name", "cnpj", "email", "celular", "password"]
            for campo in campos_obrigatorios:
                if campo not in data:
                    return make_response(jsonify({"erro": f"Campo obrigatório: {campo}"}), 400)

            user = UserService.create_user(
                name=data["name"],
                cnpj=data["cnpj"],
                email=data["email"],
                celular=data["celular"],
                password=data["password"]
            )

            return make_response(jsonify({
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "status": user.status,
                "codigo": user.codigo
            }), 201)

        except Exception as e:
            return make_response(jsonify({"erro": str(e)}), 500)