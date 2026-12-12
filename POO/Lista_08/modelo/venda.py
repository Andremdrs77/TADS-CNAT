from datetime import datetime


class Venda:
    # Situações possíveis de um pedido (o carrinho não tem situação).
    REALIZADO = "Pedido realizado"
    ENVIADO = "Pedido enviado"
    ENTREGUE = "Pedido entregue"
    SITUACOES = (REALIZADO, ENVIADO, ENTREGUE)

    def __init__(self, id, data=None, carrinho=False, total=0.0, id_cliente=0,
                 situacao="", id_entregador=0):
        self.__id = id
        self.set_data(data if data is not None else datetime.now().isoformat(timespec="seconds"))
        self.__carrinho = carrinho
        self.__total = total
        self.__id_cliente = id_cliente
        self.set_situacao(situacao)
        self.__id_entregador = id_entregador

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_data(self):
        return self.__data

    def set_data(self, data):
        try:
            data_venda = datetime.fromisoformat(data)
        except (TypeError, ValueError):
            raise ValueError("A data da venda é inválida.")
        if data_venda > datetime.now():
            raise ValueError("A data da venda não pode estar no futuro.")
        self.__data = data

    def get_carrinho(self):
        return self.__carrinho

    def set_carrinho(self, carrinho):
        self.__carrinho = carrinho

    def get_total(self):
        return self.__total

    def set_total(self, total):
        self.__total = total

    def get_id_cliente(self):
        return self.__id_cliente

    def set_id_cliente(self, id_cliente):
        self.__id_cliente = id_cliente

    def get_situacao(self):
        return self.__situacao

    def set_situacao(self, situacao):
        if situacao != "" and situacao not in Venda.SITUACOES:
            raise ValueError("Situação do pedido inválida.")
        self.__situacao = situacao

    def get_id_entregador(self):
        return self.__id_entregador

    def set_id_entregador(self, id_entregador):
        self.__id_entregador = id_entregador

    def __str__(self):
        return (f"ID: {self.__id} | Data: {self.__data} | "
                f"Carrinho: {self.__carrinho} | Total: R$ {self.__total:.2f} | "
                f"ID do cliente: {self.__id_cliente} | "
                f"Situação: {self.__situacao or '-'} | "
                f"ID do entregador: {self.__id_entregador}")

    def to_json(self):
        return {
            "id": self.__id,
            "data": self.__data,
            "carrinho": self.__carrinho,
            "total": self.__total,
            "id_cliente": self.__id_cliente,
            "situacao": self.__situacao,
            "id_entregador": self.__id_entregador
        }

    @classmethod
    def from_json(cls, dic):
        carrinho = dic["carrinho"]
        situacao = dic.get("situacao", "")
        # Vendas gravadas antes da entrega existir contam como "realizadas".
        if not carrinho and not situacao:
            situacao = cls.REALIZADO
        return cls(dic["id"], dic["data"], carrinho, dic["total"],
                   dic["id_cliente"], situacao, dic.get("id_entregador", 0))
