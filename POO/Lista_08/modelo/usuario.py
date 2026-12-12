class Usuario:
    """Classe base com os dados comuns de quem acessa o sistema
    (Cliente e Entregador herdam dela)."""

    def __init__(self, id, nome, email, fone):
        self.__id = id
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_nome(self):
        return self.__nome

    def set_nome(self, nome):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome não pode ficar vazio.")
        self.__nome = nome.strip()

    def get_email(self):
        return self.__email

    def set_email(self, email):
        if not isinstance(email, str) or not email.strip():
            raise ValueError("O e-mail não pode ficar vazio.")
        self.__email = email.strip()

    def get_fone(self):
        return self.__fone

    def set_fone(self, fone):
        self.__fone = fone

    def __str__(self):
        return (f"ID: {self.__id} | Nome: {self.__nome} | "
                f"E-mail: {self.__email} | Telefone: {self.__fone}")

    def to_json(self):
        return {
            "id": self.__id,
            "nome": self.__nome,
            "email": self.__email,
            "fone": self.__fone
        }

    @classmethod
    def from_json(cls, dic):
        return cls(dic["id"], dic["nome"], dic["email"], dic["fone"])
