from src.config.data_base import db

class Produto(db.Model):

    __tablename__ = "produtos"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    nome = db.Column(db.String(200))

    preco = db.Column(db.Float)

    quantidade = db.Column(db.Integer)

    status = db.Column(db.String(20), default="ATIVO")

    imagem = db.Column(db.String(500))