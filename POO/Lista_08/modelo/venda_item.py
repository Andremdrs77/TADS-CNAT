class VendaItem:
    def __init__(self, id, qtd, preco, id_venda=0, id_produto=0):
        self.__id = id
        self.set_qtd(qtd)
        self.set_preco(preco)
        self.__id_venda = id_venda
        self.__id_produto = id_produto

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_qtd(self):
        return self.__qtd

    def set_qtd(self, qtd):
        if not isinstance(qtd, int) or qtd < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        self.__qtd = qtd

    def get_preco(self):
        return self.__preco

    def set_preco(self, preco):
        if not isinstance(preco, (int, float)) or preco < 0:
            raise ValueError("O preço do item não pode ser negativo.")
        self.__preco = float(preco)

    def get_id_venda(self):
        return self.__id_venda

    def set_id_venda(self, id_venda):
        self.__id_venda = id_venda

    def get_id_produto(self):
        return self.__id_produto

    def set_id_produto(self, id_produto):
        self.__id_produto = id_produto

    def __str__(self):
        return (f"ID: {self.__id} | Quantidade: {self.__qtd} | "
                f"Preço: R$ {self.__preco:.2f} | ID da venda: {self.__id_venda} | "
                f"ID do produto: {self.__id_produto}")

    def to_json(self):
        return {
            "id": self.__id,
            "qtd": self.__qtd,
            "preco": self.__preco,
            "id_venda": self.__id_venda,
            "id_produto": self.__id_produto
        }

    @classmethod
    def from_json(cls, dic):
        return cls(dic["id"], dic["qtd"], dic["preco"],
                   dic["id_venda"], dic["id_produto"])

