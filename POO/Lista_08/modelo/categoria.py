class Categoria:
    def __init__(self, id, descricao):
        self.__id = id
        self.set_descricao(descricao)

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_descricao(self):
        return self.__descricao

    def set_descricao(self, descricao):
        if not isinstance(descricao, str) or not descricao.strip():
            raise ValueError("A descrição não pode ficar vazia.")
        self.__descricao = descricao.strip()

    def __str__(self):
        return f"ID: {self.__id} | Descrição: {self.__descricao}"

    def to_json(self):
        return {"id": self.__id, "descricao": self.__descricao}

    @classmethod
    def from_json(cls, dic):
        return cls(dic["id"], dic["descricao"])

