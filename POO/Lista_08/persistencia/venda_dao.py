from modelo.venda import Venda
from persistencia.dao import DAO


class VendaDAO(DAO):
    classe = Venda
    arquivo = "vendas.json"
    objetos = []

