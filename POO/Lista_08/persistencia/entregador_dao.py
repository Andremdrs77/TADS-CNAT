from modelo.entregador import Entregador
from persistencia.dao import DAO


class EntregadorDAO(DAO):
    classe = Entregador
    arquivo = "entregadores.json"
    objetos = []
