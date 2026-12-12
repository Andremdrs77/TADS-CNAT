from modelo.cliente import Cliente
from persistencia.dao import DAO


class ClienteDAO(DAO):
    classe = Cliente
    arquivo = "clientes.json"
    objetos = []

