import json
import streamlit as st
from datetime import datetime
from pathlib import Path


class Cliente:
    def __init__(self, id, nome, email, fone):
        self.__id = id
        self.set_nome(nome)
        self.set_email(email)
        self.__fone = fone

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_nome(self):
        return self.__nome

    def set_nome(self, nome):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome do cliente não pode ficar vazio.")
        self.__nome = nome.strip()

    def get_email(self):
        return self.__email

    def set_email(self, email):
        if not isinstance(email, str) or not email.strip():
            raise ValueError("O e-mail do cliente não pode ficar vazio.")
        self.__email = email.strip()

    def get_fone(self):
        return self.__fone

    def set_fone(self, fone):
        self.__fone = fone

    def __str__(self):
        return (f"ID: {self.__id} | Nome: {self.__nome} | "
                f"E-mail: {self.__email} | Telefone: {self.__fone}")

    def to_json(self):
        return {
            "id": self.__id,
            "nome": self.__nome,
            "email": self.__email,
            "fone": self.__fone
        }

    @classmethod
    def from_json(cls, dic):
        return cls(dic["id"], dic["nome"], dic["email"], dic["fone"])


class Categoria:
    def __init__(self, id, descricao):
        self.__id = id
        self.set_descricao(descricao)

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_descricao(self):
        return self.__descricao

    def set_descricao(self, descricao):
        if not isinstance(descricao, str) or not descricao.strip():
            raise ValueError("A descrição não pode ficar vazia.")
        self.__descricao = descricao.strip()

    def __str__(self):
        return f"ID: {self.__id} | Descrição: {self.__descricao}"

    def to_json(self):
        return {"id": self.__id, "descricao": self.__descricao}

    @classmethod
    def from_json(cls, dic):
        return cls(dic["id"], dic["descricao"])


class Produto:
    def __init__(self, id, descricao, preco, estoque, id_categoria):
        self.__id = id
        self.set_descricao(descricao)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self.__id_categoria = id_categoria

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_descricao(self):
        return self.__descricao

    def set_descricao(self, descricao):
        self.__descricao = descricao

    def get_preco(self):
        return self.__preco

    def set_preco(self, preco):
        if not isinstance(preco, (int, float)) or preco < 0:
            raise ValueError("O preço do item não pode ser negativo.")
        self.__preco = float(preco)

    def get_estoque(self):
        return self.__estoque

    def set_estoque(self, estoque):
        if not isinstance(estoque, int) or estoque < 0:
            raise ValueError("O estoque não pode ser negativo.")
        self.__estoque = estoque

    def get_id_categoria(self):
        return self.__id_categoria

    def set_id_categoria(self, id_categoria):
        self.__id_categoria = id_categoria

    def __str__(self):
        return (f"ID: {self.__id} | Descrição: {self.__descricao} | "
                f"Preço: R$ {self.__preco:.2f} | Estoque: {self.__estoque} | "
                f"ID da categoria: {self.__id_categoria}")

    def to_json(self):
        return {
            "id": self.__id,
            "descricao": self.__descricao,
            "preco": self.__preco,
            "estoque": self.__estoque,
            "id_categoria": self.__id_categoria
        }

    @classmethod
    def from_json(cls, dic):
        return cls(dic["id"], dic["descricao"], dic["preco"],
                   dic["estoque"], dic["id_categoria"])


class Venda:
    def __init__(self, id, data=None, carrinho=False, total=0.0, id_cliente=0):
        self.__id = id
        self.set_data(data if data is not None else datetime.now().isoformat(timespec="seconds"))
        self.__carrinho = carrinho
        self.__total = total
        self.__id_cliente = id_cliente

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

    def __str__(self):
        return (f"ID: {self.__id} | Data: {self.__data} | "
                f"Carrinho: {self.__carrinho} | Total: R$ {self.__total:.2f} | "
                f"ID do cliente: {self.__id_cliente}")

    def to_json(self):
        return {
            "id": self.__id,
            "data": self.__data,
            "carrinho": self.__carrinho,
            "total": self.__total,
            "id_cliente": self.__id_cliente
        }

    @classmethod
    def from_json(cls, dic):
        return cls(dic["id"], dic["data"], dic["carrinho"],
                   dic["total"], dic["id_cliente"])


class VendaItem:
    def __init__(self, id, qtd, preco, id_venda=0, id_produto=0):
        self.__id = id
        self.set_qtd(qtd)
        self.set_preco(preco)
        self.__id_venda = id_venda
        self.__id_produto = id_produto

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_qtd(self):
        return self.__qtd

    def set_qtd(self, qtd):
        if not isinstance(qtd, int) or qtd < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        self.__qtd = qtd

    def get_preco(self):
        return self.__preco

    def set_preco(self, preco):
        if not isinstance(preco, (int, float)) or preco < 0:
            raise ValueError("O preço do item não pode ser negativo.")
        self.__preco = float(preco)

    def get_id_venda(self):
        return self.__id_venda

    def set_id_venda(self, id_venda):
        self.__id_venda = id_venda

    def get_id_produto(self):
        return self.__id_produto

    def set_id_produto(self, id_produto):
        self.__id_produto = id_produto

    def __str__(self):
        return (f"ID: {self.__id} | Quantidade: {self.__qtd} | "
                f"Preço: R$ {self.__preco:.2f} | ID da venda: {self.__id_venda} | "
                f"ID do produto: {self.__id_produto}")

    def to_json(self):
        return {
            "id": self.__id,
            "qtd": self.__qtd,
            "preco": self.__preco,
            "id_venda": self.__id_venda,
            "id_produto": self.__id_produto
        }

    @classmethod
    def from_json(cls, dic):
        return cls(dic["id"], dic["qtd"], dic["preco"],
                   dic["id_venda"], dic["id_produto"])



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
        return Path(__file__).resolve().parent / cls.arquivo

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


class ClienteDAO(DAO):
    classe = Cliente
    arquivo = "clientes.json"
    objetos = []


class VendaDAO(DAO):
    classe = Venda
    arquivo = "vendas.json"
    objetos = []


class VendaItemDAO(DAO):
    classe = VendaItem
    arquivo = "venda_itens.json"
    objetos = []


class ProdutoDAO(DAO):
    classe = Produto
    arquivo = "produtos.json"
    objetos = []


class CategoriaDAO(DAO):
    classe = Categoria
    arquivo = "categorias.json"
    objetos = []



class Service:
    @staticmethod
    def _proximo_id(dao):
        objetos = dao.Listar()
        return max((obj.get_id() for obj in objetos), default=0) + 1

    @staticmethod
    def autenticar(email):
        email = email.strip().lower()
        for cliente in ClienteDAO.Listar():
            if cliente.get_email().strip().lower() == email:
                return cliente
        return None

    @staticmethod
    def abrir_conta(nome, email, fone):
        if not nome.strip() or not email.strip() or not fone.strip():
            raise ValueError("Preencha todos os campos.")
        if email.strip().lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado ao administrador.")
        if any(c.get_email().strip().lower() == email.strip().lower()
               for c in ClienteDAO.Listar()):
            raise ValueError("Já existe uma conta com esse e-mail.")
        return Service.cliente_inserir(nome.strip(), email.strip(), fone.strip())

    @staticmethod
    def cliente_inserir(nome, email, fone):
        if any(c.get_email().strip().lower() == email.strip().lower()
               for c in ClienteDAO.Listar()):
            raise ValueError("Já existe um cliente cadastrado com esse e-mail.")
        obj = Cliente(Service._proximo_id(ClienteDAO), nome, email, fone)
        ClienteDAO.Inserir(obj)
        return obj

    @staticmethod
    def cliente_listar():
        return ClienteDAO.Listar()

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO.Listar_Id(id)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone):
        if not nome.strip() or not email.strip():
            raise ValueError("Nome e e-mail não podem ficar vazios.")
        if ClienteDAO.Listar_Id(id) is None:
            return False
        email_normalizado = email.strip().lower()
        if any(c.get_id() != id and c.get_email().strip().lower() == email_normalizado
               for c in ClienteDAO.Listar()):
            raise ValueError("Esse e-mail já está cadastrado.")
        return ClienteDAO.Atualizar(Cliente(id, nome.strip(), email.strip(), fone))

    @staticmethod
    def cliente_excluir(id):
        if any(v.get_id_cliente() == id for v in VendaDAO.Listar()):
            raise ValueError("Não é possível excluir cliente que possui carrinho ou vendas cadastradas.")
        return ClienteDAO.Excluir(id)

    @staticmethod
    def categoria_inserir(descricao):
        if any(c.get_descricao().strip().lower() == descricao.strip().lower()
               for c in CategoriaDAO.Listar()):
            raise ValueError("Já existe uma categoria com essa descrição.")
        obj = Categoria(Service._proximo_id(CategoriaDAO), descricao)
        CategoriaDAO.Inserir(obj)
        return obj

    @staticmethod
    def categoria_listar():
        return CategoriaDAO.Listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO.Listar_Id(id)

    @staticmethod
    def categoria_atualizar(id, descricao):
        if any(c.get_id() != id and c.get_descricao().strip().lower() == descricao.strip().lower()
               for c in CategoriaDAO.Listar()):
            raise ValueError("Já existe uma categoria com essa descrição.")
        if CategoriaDAO.Listar_Id(id) is None:
            raise ValueError("Categoria não encontrada.")
        return CategoriaDAO.Atualizar(Categoria(id, descricao))

    @staticmethod
    def categoria_excluir(id):
        if any(p.get_id_categoria() == id for p in ProdutoDAO.Listar()):
            raise ValueError("Existem produtos vinculados a essa categoria.")
        return CategoriaDAO.Excluir(id)

    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria):
        if any(p.get_descricao().strip().lower() == descricao.strip().lower()
               for p in ProdutoDAO.Listar()):
            raise ValueError("Já existe um produto com essa descrição.")
        if CategoriaDAO.Listar_Id(id_categoria) is None:
            raise ValueError("Categoria não encontrada.")
        if preco < 0 or estoque < 0:
            raise ValueError("Preço e estoque não podem ser negativos.")
        obj = Produto(Service._proximo_id(ProdutoDAO), descricao, preco,
                      estoque, id_categoria)
        ProdutoDAO.Inserir(obj)
        return obj

    @staticmethod
    def produto_listar():
        return ProdutoDAO.Listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO.Listar_Id(id)

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria):
        if any(p.get_id() != id and p.get_descricao().strip().lower() == descricao.strip().lower()
               for p in ProdutoDAO.Listar()):
            raise ValueError("Já existe um produto com essa descrição.")
        if ProdutoDAO.Listar_Id(id) is None:
            return False
        if CategoriaDAO.Listar_Id(id_categoria) is None:
            raise ValueError("Categoria não encontrada.")
        if preco < 0 or estoque < 0:
            raise ValueError("Preço e estoque não podem ser negativos.")
        return ProdutoDAO.Atualizar(
            Produto(id, descricao, preco, estoque, id_categoria)
        )

    @staticmethod
    def produto_excluir(id):
        if any(i.get_id_produto() == id for i in VendaItemDAO.Listar()):
            raise ValueError("Não é possível excluir produto incluído em carrinho ou venda.")
        return ProdutoDAO.Excluir(id)

    @staticmethod
    def produto_reajustar(percentual):
        if percentual == 0:
            raise ValueError("O percentual de reajuste não pode ser zero.")
        if percentual <= -100:
            raise ValueError("O percentual deve ser maior que -100%.")
        for produto in ProdutoDAO.Listar():
            produto.set_preco(round(produto.get_preco() * (1 + percentual / 100), 2))
            ProdutoDAO.Atualizar(produto)

    @staticmethod
    def _carrinho_cliente(id_cliente):
        for venda in VendaDAO.Listar():
            if venda.get_id_cliente() == id_cliente and venda.get_carrinho():
                return venda
        venda = Venda(Service._proximo_id(VendaDAO), carrinho=True,
                      total=0.0, id_cliente=id_cliente)
        VendaDAO.Inserir(venda)
        return venda

    @staticmethod
    def carrinho_listar(id_cliente):
        venda = Service._carrinho_cliente(id_cliente)
        itens = [i for i in VendaItemDAO.Listar()
                 if i.get_id_venda() == venda.get_id()]
        return venda, itens

    @staticmethod
    def carrinho_adicionar(id_cliente, id_produto, quantidade):
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        produto = ProdutoDAO.Listar_Id(id_produto)
        if produto is None:
            raise ValueError("Produto não encontrado.")
        venda, itens = Service.carrinho_listar(id_cliente)
        item_existente = next((i for i in itens
                               if i.get_id_produto() == id_produto), None)
        quantidade_atual = item_existente.get_qtd() if item_existente else 0
        if quantidade_atual + quantidade > produto.get_estoque():
            raise ValueError("Estoque insuficiente.")
        if item_existente:
            item_existente.set_qtd(quantidade_atual + quantidade)
            item_existente.set_preco(produto.get_preco())
            VendaItemDAO.Atualizar(item_existente)
        else:
            item = VendaItem(Service._proximo_id(VendaItemDAO), quantidade,
                             produto.get_preco(), venda.get_id(), id_produto)
            VendaItemDAO.Inserir(item)
        Service._atualizar_total(venda)
        return venda

    @staticmethod
    def carrinho_remover(id_cliente, id_item):
        venda, itens = Service.carrinho_listar(id_cliente)
        item = next((i for i in itens if i.get_id() == id_item), None)
        if item is None:
            return False
        VendaItemDAO.Excluir(id_item)
        Service._atualizar_total(venda)
        return True

    @staticmethod
    def _atualizar_total(venda):
        itens = [i for i in VendaItemDAO.Listar()
                 if i.get_id_venda() == venda.get_id()]
        venda.set_total(round(sum(i.get_qtd() * i.get_preco() for i in itens), 2))
        VendaDAO.Atualizar(venda)

    @staticmethod
    def carrinho_comprar(id_cliente):
        venda, itens = Service.carrinho_listar(id_cliente)
        if not itens:
            raise ValueError("O carrinho está vazio.")
        for item in itens:
            produto = ProdutoDAO.Listar_Id(item.get_id_produto())
            if produto is None or produto.get_estoque() < item.get_qtd():
                raise ValueError("Estoque insuficiente ou produto indisponível para concluir a compra.")
            if item.get_qtd() <= 0:
                raise ValueError("A quantidade do produto deve ser maior que zero.")
        for item in itens:
            produto = ProdutoDAO.Listar_Id(item.get_id_produto())
            produto.set_estoque(produto.get_estoque() - item.get_qtd())
            ProdutoDAO.Atualizar(produto)
        venda.set_carrinho(False)
        venda.set_data(datetime.now().isoformat(timespec="seconds"))
        Service._atualizar_total(venda)
        VendaDAO.Atualizar(venda)
        return venda

    @staticmethod
    def compras_cliente(id_cliente):
        return [v for v in VendaDAO.Listar()
                if v.get_id_cliente() == id_cliente and not v.get_carrinho()]

    @staticmethod
    def vendas_listar():
        return [v for v in VendaDAO.Listar() if not v.get_carrinho()]

    @staticmethod
    def itens_venda(id_venda):
        return [i for i in VendaItemDAO.Listar()
                if i.get_id_venda() == id_venda]



def _formatar_dinheiro(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


class AutenticacaoUI:
    @staticmethod
    def Main():
        st.title("Sistema de Comércio Eletrônico")
        entrar, abrir = st.tabs(["Entrar no sistema", "Abrir conta"])

        with 
