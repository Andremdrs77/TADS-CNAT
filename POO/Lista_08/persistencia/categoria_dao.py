from modelo.categoria import Categoria
from persistencia.dao import DAO


class CategoriaDAO(DAO):
    classe = Categoria
    arquivo = "categorias.json"
    objetos = []

