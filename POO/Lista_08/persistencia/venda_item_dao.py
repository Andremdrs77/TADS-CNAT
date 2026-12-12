from modelo.venda_item import VendaItem
from persistencia.dao import DAO


class VendaItemDAO(DAO):
    classe = VendaItem
    arquivo = "venda_itens.json"
    objetos = []

