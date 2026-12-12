from datetime import datetime


class Avaliacao:
    """Avaliação de um produto feita por um cliente (nota de 1 a 5 e comentário)."""

    NOTA_MIN = 1
    NOTA_MAX = 5
    TAMANHO_MAX_COMENTARIO = 500

    def __init__(self, id, id_cliente, id_produto, nota, comentario="", data=None):
        self.__id = id
        self.__id_cliente = id_cliente
        self.__id_produto = id_produto
        self.set_nota(nota)
        self.set_comentario(comentario)
        self.__data = data if data is not None else datetime.now().isoformat(timespec="seconds")

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_id_cliente(self):
        return self.__id_cliente

    def set_id_cliente(self, id_cliente):
        self.__id_cliente = id_cliente

    def get_id_produto(self):
        return self.__id_produto

    def set_id_produto(self, id_produto):
        self.__id_produto = id_produto

    def get_nota(self):
        return self.__nota

    def set_nota(self, nota):
        if (not isinstance(nota, int) or isinstance(nota, bool)
                or not Avaliacao.NOTA_MIN <= nota <= Avaliacao.NOTA_MAX):
            raise ValueError("Escolha uma nota de 1 a 5 estrelas.")
        self.__nota = nota

    def get_comentario(self):
        return self.__comentario

    def set_comentario(self, comentario):
        if comentario is None:
            comentario = ""
        if not isinstance(comentario, str):
            raise ValueError("O comentário é inválido.")
        comentario = comentario.strip()
        if len(comentario) > Avaliacao.TAMANHO_MAX_COMENTARIO:
            raise ValueError(f"O comentário pode ter no máximo "
                             f"{Avaliacao.TAMANHO_MAX_COMENTARIO} caracteres.")
        self.__comentario = comentario

    def get_data(self):
        return self.__data

    def set_data(self, data):
        self.__data = data

    def __str__(self):
        return (f"ID: {self.__id} | Cliente: {self.__id_cliente} | "
                f"Produto: {self.__id_produto} | Nota: {self.__nota} | "
                f"Comentário: {self.__comentario or '-'} | Data: {self.__data}")

    def to_json(self):
        return {
            "id": self.__id,
            "id_cliente": self.__id_cliente,
            "id_produto": self.__id_produto,
            "nota": self.__nota,
            "comentario": self.__comentario,
            "data": self.__data
        }

    @classmethod
    def from_json(cls, dic):
        return cls(dic["id"], dic["id_cliente"], dic["id_produto"],
                   dic["nota"], dic.get("comentario", ""), dic.get("data"))
