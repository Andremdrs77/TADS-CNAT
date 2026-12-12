import json
from pathlib import Path

class DAO:
    classe = None
    arquivo = ""
    objetos = []

    @classmethod
    def Inserir(cls, obj):
        if cls.Listar_Id(obj.get_id()) is not None:
            raise ValueError("Já existe um registro com esse ID.")
        cls.objetos.append(obj)
        cls.Salvar()

    @classmethod
    def Listar(cls):
        return cls.objetos

    @classmethod
    def Listar_Id(cls, id):
        for obj in cls.objetos:
            if obj.get_id() == id:
                return obj
        return None

    @classmethod
    def Atualizar(cls, obj):
        for i, atual in enumerate(cls.objetos):
            if atual.get_id() == obj.get_id():
                cls.objetos[i] = obj
                cls.Salvar()
                return True
        return False

    @classmethod
    def Excluir(cls, id):
        for i, obj in enumerate(cls.objetos):
            if obj.get_id() == id:
                del cls.objetos[i]
                cls.Salvar()
                return True
        return False

    @classmethod
    def _caminho_arquivo(cls):
        return Path(__file__).resolve().parents[1] / cls.arquivo

    @classmethod
    def Abrir(cls):
        caminho = cls._caminho_arquivo()
        if not caminho.exists():
            cls.objetos = []
            return
        try:
            with caminho.open("r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)
            if not isinstance(dados, list):
                raise ValueError(f"{caminho.name} deve conter uma lista JSON.")
            cls.objetos = [cls.classe.from_json(item) for item in dados]
        except (json.JSONDecodeError, TypeError, KeyError) as erro:
            raise ValueError(f"Não foi possível ler {caminho.name}: {erro}")

    @classmethod
    def Salvar(cls):
        caminho = cls._caminho_arquivo()
        with caminho.open("w", encoding="utf-8") as arquivo:
            json.dump([obj.to_json() for obj in cls.objetos],
                      arquivo, ensure_ascii=False, indent=4)

