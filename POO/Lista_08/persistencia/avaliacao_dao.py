from modelo.avaliacao import Avaliacao
from persistencia.dao import DAO


class AvaliacaoDAO(DAO):
    classe = Avaliacao
    arquivo = "avaliacoes.json"
    objetos = []
