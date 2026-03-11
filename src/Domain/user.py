class UserDomain:
    def __init__(self, id, name, email, celular, password_hash, status):
        self.id = id
        self.name = name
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
