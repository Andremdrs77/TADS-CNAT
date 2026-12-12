class Produto:
    def __init__(self, id, descricao, preco, estoque, id_categoria, imagem=""):
        self.__id = id
        self.set_descricao(descricao)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self.__id_categoria = id_categoria
        self.set_imagem(imagem)

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_descricao(self):
        return self.__descricao

    def set_descricao(self, descricao):
        self.__descricao = descricao

    def get_preco(self):
        return self.__preco

    def set_preco(self, preco):
        if not isinstance(preco, (int, float)) or preco < 0:
            raise ValueError("O preço do item não pode ser negativo.")
        self.__preco = float(preco)

    def get_estoque(self):
        return self.__estoque

    def set_estoque(self, estoque):
        if not isinstance(estoque, int) or estoque < 0:
            raise ValueError("O estoque não pode ser negativo.")
        self.__estoque = estoque

    def get_id_categoria(self):
        return self.__id_categoria

    def set_id_categoria(self, id_categoria):
        self.__id_categoria = id_categoria

    def get_imagem(self):
        """Nome do arquivo da imagem (na pasta imagens/). Vazio = sem imagem."""
        return self.__imagem

    def set_imagem(self, imagem):
        self.__imagem = imagem if isinstance(imagem, str) else ""

    def __str__(self):
        return (f"ID: {self.__id} | Descrição: {self.__descricao} | "
                f"Preço: R$ {self.__preco:.2f} | Estoque: {self.__estoque} | "
                f"ID da categoria: {self.__id_categoria} | "
                f"Imagem: {self.__imagem or '-'}")

    def to_json(self):
        return {
            "id": self.__id,
            "descricao": self.__descricao,
            "preco": self.__preco,
            "estoque": self.__estoque,
            "id_categoria": self.__id_categoria,
            "imagem": self.__imagem
        }

    @classmethod
    def from_json(cls, dic):
        return cls(dic["id"], dic["descricao"], dic["preco"],
                   dic["estoque"], dic["id_categoria"],
                   dic.get("imagem", ""))
