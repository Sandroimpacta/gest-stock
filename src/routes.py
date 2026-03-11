from src.Application.Service.produto_service import ProdutoService
from src.Application.Controllers.user_controller import UserController
from src.Application.Controllers.auth_controller import AuthController
from flask import jsonify, make_response, request

from src.config.jwt_config import token_required


def init_routes(app):

    @app.route('/api', methods=['GET'])
    def health():
        return make_response(jsonify({
            "mensagem": "API - OK; Docker - Up",
        }), 200)

    @app.route('/user', methods=['POST'])
    def register_user():
        return UserController.register_user()
    
    @app.route("/api/auth/login", methods=["POST"])
    def login():
        return AuthController.login()
    

    @app.route("/api/products", methods=["POST"])
    @token_required
    def create_product(current_seller):

        data = request.json

        produto = ProdutoService.create_product(
            current_seller.id,
            data["nome"],
            data["preco"],
            data["quantidade"],
            data["img"]
        )

        return {"id": produto.id}



    # app.add_url_rule(
    #     "/api/auth/login",
    #     view_func=AuthController.login,
    #     methods=["POST"]
    # )

    # app.add_url_rule(
    #     "/api/auth/refresh",
    #     view_func=AuthController.refresh,
    #     methods=["POST"]
    # )