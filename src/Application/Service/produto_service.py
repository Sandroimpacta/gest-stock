from src.Infrastructure.Model.produto import Produto
from src.config.data_base import db


class ProdutoService:

    @staticmethod
    def create_produto(user_id, nome, preco, quantidade, imagem):

        produto = Produto(
            user_id=user_id,
            nome=nome,
            preco=preco,
            quantidade=quantidade,
            imagem=imagem
        )

        db.session.add(produto)
        db.session.commit()

        return produto


    @staticmethod
    def list_produtos(user_id):

        return Produto.query.filter_by(
            user_id=user_id
        ).all()