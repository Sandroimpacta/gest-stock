# src/Infrastructure/Model/refresh_token.py

from src.config.data_base import db
from datetime import datetime

class RefreshToken(db.Model):

    __tablename__ = "refresh_tokens"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))

    token = db.Column(db.String(500))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    