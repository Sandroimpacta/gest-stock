from src.config.data_base import db

class Venda(db.Model):

    __tablename__ = "vendas"

    id = db.Column(db.Integer, primary_key=True)

    produto_id = db.Column(
        db.Integer,
        db.ForeignKey("produtos.id")
    )

    venda_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id")
    )

    quantidade = db.Column(db.Integer)

    preco_venda = db.Column(db.Float)