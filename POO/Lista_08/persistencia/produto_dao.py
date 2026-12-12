from modelo.produto import Produto
from persistencia.dao import DAO


class ProdutoDAO(DAO):
    classe = Produto
    arquivo = "produtos.json"
    objetos = []

