class UserDomain:
    def __init__(self, id, nome, email, celular, password_hash, status):
        self.id = id
        self.nome = nome
        self.email = email
        self.celular = celular
        self.password_hash = password_hash
        self.status = status    
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,   
        }
