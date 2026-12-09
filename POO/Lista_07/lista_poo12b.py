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

        with entrar:
            with st.form("login"):
                email = st.text_input("E-mail cadastrado")
                enviar = st.form_submit_button("Entrar")
            if enviar:
                usuario = Service.autenticar(email)
                if usuario is None:
                    st.error("Conta não encontrada. Confira o e-mail ou abra uma conta.")
                else:
                    st.session_state.usuario_id = usuario.get_id()
                    st.session_state.usuario_email = usuario.get_email()
                    st.session_state.perfil = (
                        "admin" if usuario.get_email().strip().lower() == "admin"
                        else "cliente"
                    )
                    st.rerun()

        with abrir:
            st.caption("Cadastre-se para comprar produtos.")
            with st.form("abrir_conta"):
                nome = st.text_input("Nome completo")
                email_novo = st.text_input("E-mail")
                fone = st.text_input("Telefone")
                criar = st.form_submit_button("Criar conta")
            if criar:
                try:
                    usuario = Service.abrir_conta(nome, email_novo, fone)
                    st.success("Conta criada. Agora entre usando seu e-mail.")
                except ValueError as erro:
                    st.error(str(erro))


class ManterClienteUI:
    @staticmethod
    def Main():
        st.title("Manter cadastro de clientes")
        operacao = st.radio("Operação", ["Listar", "Inserir", "Atualizar", "Excluir"],
                            horizontal=True)
        clientes = Service.cliente_listar()
        if operacao == "Listar":
            if clientes:
                st.dataframe([{"ID": c.get_id(), "Nome": c.get_nome(),
                               "E-mail": c.get_email(), "Telefone": c.get_fone()}
                              for c in clientes], use_container_width=True, hide_index=True)
            else:
                st.info("Nenhum cliente cadastrado.")
        elif operacao == "Inserir":
            with st.form("cliente_novo"):
                nome = st.text_input("Nome")
                email = st.text_input("E-mail")
                fone = st.text_input("Telefone")
                enviar = st.form_submit_button("Cadastrar")
            if enviar:
                try:
                    c = Service.abrir_conta(nome, email, fone)
                    st.success(f"Cliente cadastrado. ID: {c.get_id()}")
                except ValueError as erro:
                    st.error(str(erro))
        elif operacao == "Atualizar":
            if not clientes:
                st.info("Nenhum cliente cadastrado.")
                return
            id_cliente = st.selectbox("Cliente", [c.get_id() for c in clientes])
            atual = Service.cliente_listar_id(id_cliente)
            with st.form("cliente_editar"):
                nome = st.text_input("Nome", atual.get_nome())
                email = st.text_input("E-mail", atual.get_email())
                fone = st.text_input("Telefone", atual.get_fone())
                enviar = st.form_submit_button("Salvar alterações")
            if enviar:
                try:
                    Service.cliente_atualizar(id_cliente, nome, email, fone)
                    st.success("Cliente atualizado.")
                except ValueError as erro:
                    st.error(str(erro))
        else:
            if not clientes:
                st.info("Nenhum cliente cadastrado.")
                return
            opcoes = {f"{c.get_id()} - {c.get_nome()}": c.get_id() for c in clientes}
            escolha = st.selectbox("Cliente", list(opcoes))
            if st.button("Excluir cliente", type="primary"):
                try:
                    Service.cliente_excluir(opcoes[escolha])
                    st.success("Cliente excluído.")
                except ValueError as erro:
                    st.error(str(erro))


class ManterCategoriaUI:
    @staticmethod
    def Main():
        st.title("Manter cadastro de categorias")
        operacao = st.radio("Operação", ["Listar", "Inserir", "Atualizar", "Excluir"],
                            horizontal=True)
        categorias = Service.categoria_listar()
        if operacao == "Listar":
            st.dataframe([{"ID": c.get_id(), "Descrição": c.get_descricao()}
                          for c in categorias], use_container_width=True, hide_index=True)
            if not categorias:
                st.info("Nenhuma categoria cadastrada.")
        elif operacao == "Inserir":
            with st.form("categoria_nova"):
                descricao = st.text_input("Descrição")
                enviar = st.form_submit_button("Cadastrar")
            if enviar:
                try:
                    c = Service.categoria_inserir(descricao)
                    st.success(f"Categoria cadastrada. ID: {c.get_id()}")
                except ValueError as erro:
                    st.error(str(erro))
        elif operacao == "Atualizar":
            if not categorias:
                st.info("Nenhuma categoria cadastrada.")
                return
            id_categoria = st.selectbox("Categoria", [c.get_id() for c in categorias])
            atual = Service.categoria_listar_id(id_categoria)
            with st.form("categoria_editar"):
                descricao = st.text_input("Descrição", atual.get_descricao())
                enviar = st.form_submit_button("Salvar")
            if enviar:
                try:
                    Service.categoria_atualizar(id_categoria, descricao)
                    st.success("Categoria atualizada.")
                except ValueError as erro:
                    st.error(str(erro))
        else:
            if not categorias:
                st.info("Nenhuma categoria cadastrada.")
                return
            opcoes = {f"{c.get_id()} - {c.get_descricao()}": c.get_id() for c in categorias}
            escolha = st.selectbox("Categoria", list(opcoes))
            if st.button("Excluir categoria", type="primary"):
                try:
                    Service.categoria_excluir(opcoes[escolha])
                    st.success("Categoria excluída.")
                except ValueError as erro:
                    st.error(str(erro))


class ManterProdutoUI:
    @staticmethod
    def Main():
        st.title("Manter cadastro de produtos")
        operacao = st.radio("Operação", ["Listar", "Inserir", "Atualizar", "Excluir"],
                            horizontal=True)
        produtos = Service.produto_listar()
        categorias = Service.categoria_listar()
        nomes = {c.get_id(): c.get_descricao() for c in categorias}
        if operacao == "Listar":
            st.dataframe([{"ID": p.get_id(), "Descrição": p.get_descricao(),
                           "Preço": _formatar_dinheiro(p.get_preco()),
                           "Estoque": p.get_estoque(),
                           "Categoria": nomes.get(p.get_id_categoria(), "Indefinida")}
                          for p in produtos], use_container_width=True, hide_index=True)
            if not produtos:
                st.info("Nenhum produto cadastrado.")
        elif operacao == "Inserir":
            if not categorias:
                st.warning("Cadastre uma categoria antes de inserir produtos.")
                return
            with st.form("produto_novo"):
                descricao = st.text_input("Descrição")
                preco = st.number_input("Preço (R$)", min_value=0.0, step=0.5)
                estoque = st.number_input("Estoque", min_value=0, step=1)
                id_categoria = st.selectbox("Categoria", list(nomes),
                                            format_func=lambda x: nomes[x])
                enviar = st.form_submit_button("Cadastrar")
            if enviar:
                try:
                    p = Service.produto_inserir(descricao, preco, int(estoque), id_categoria)
                    st.success(f"Produto cadastrado. ID: {p.get_id()}")
                except ValueError as erro:
                    st.error(str(erro))
        elif operacao == "Atualizar":
            if not produtos or not categorias:
                st.info("Cadastre produtos e categorias antes de atualizar.")
                return
            id_produto = st.selectbox("Produto", [p.get_id() for p in produtos])
            atual = Service.produto_listar_id(id_produto)
            ids = list(nomes)
            indice = ids.index(atual.get_id_categoria()) if atual.get_id_categoria() in ids else 0
            with st.form("produto_editar"):
                descricao = st.text_input("Descrição", atual.get_descricao())
                preco = st.number_input("Preço (R$)", min_value=0.0,
                                        value=float(atual.get_preco()), step=0.5)
                estoque = st.number_input("Estoque", min_value=0,
                                          value=int(atual.get_estoque()), step=1)
                id_categoria = st.selectbox("Categoria", ids, index=indice,
                                            format_func=lambda x: nomes[x])
                enviar = st.form_submit_button("Salvar")
            if enviar:
                try:
                    Service.produto_atualizar(id_produto, descricao, preco,
                                              int(estoque), id_categoria)
                    st.success("Produto atualizado.")
                except ValueError as erro:
                    st.error(str(erro))
        else:
            if not produtos:
                st.info("Nenhum produto cadastrado.")
                return
            opcoes = {f"{p.get_id()} - {p.get_descricao()}": p.get_id() for p in produtos}
            escolha = st.selectbox("Produto", list(opcoes))
            if st.button("Excluir produto", type="primary"):
                try:
                    Service.produto_excluir(opcoes[escolha])
                    st.success("Produto excluído.")
                except ValueError as erro:
                    st.error(str(erro))


class ReajustarProdutoUI:
    @staticmethod
    def Main():
        st.title("Reajustar preço dos produtos")
        with st.form("reajuste"):
            percentual = st.number_input("Percentual (%)", value=0.0, step=1.0)
            enviar = st.form_submit_button("Aplicar reajuste")
        if enviar:
            try:
                Service.produto_reajustar(percentual)
                st.success("Preços atualizados.")
            except ValueError as erro:
                st.error(str(erro))
        st.dataframe([{"Produto": p.get_descricao(),
                       "Preço": _formatar_dinheiro(p.get_preco())}
                      for p in Service.produto_listar()],
                     use_container_width=True, hide_index=True)


class LojaUI:
    @staticmethod
    def listar_produtos():
        st.title("Produtos disponíveis")
        produtos = Service.produto_listar()
        categorias = {c.get_id(): c.get_descricao() for c in Service.categoria_listar()}
        if not produtos:
            st.info("Não há produtos cadastrados.")
            return
        for p in produtos:
            with st.container(border=True):
                c1, c2, c3 = st.columns([3, 2, 2])
                c1.subheader(p.get_descricao())
                c1.caption(categorias.get(p.get_id_categoria(), ""))
                c2.write(_formatar_dinheiro(p.get_preco()))
                c2.caption(f"Estoque: {p.get_estoque()}")
                with c3:
                    quantidade = st.number_input("Quantidade", min_value=1,
                                                 max_value=max(1, p.get_estoque()),
                                                 value=1, key=f"qtd_{p.get_id()}",
                                                 disabled=p.get_estoque() <= 0)
                    if st.button("Adicionar ao carrinho", key=f"add_{p.get_id()}",
                                 disabled=p.get_estoque() <= 0):
                        try:
                            Service.carrinho_adicionar(
                                st.session_state.usuario_id, p.get_id(), quantidade
                            )
                            st.success("Produto adicionado ao carrinho.")
                        except ValueError as erro:
                            st.error(str(erro))


class CarrinhoUI:
    @staticmethod
    def Main():
        st.title("Meu carrinho")
        mensagem = st.session_state.pop("mensagem_compra", None)
        if mensagem:
            st.success(mensagem)
        venda, itens = Service.carrinho_listar(st.session_state.usuario_id)
        if not itens:
            st.info("Seu carrinho está vazio.")
            return
        for item in itens:
            produto = Service.produto_listar_id(item.get_id_produto())
            nome = produto.get_descricao() if produto else "Produto removido"
            c1, c2, c3, c4 = st.columns([3, 1, 1, 1])
            c1.write(nome)
            c2.write(f"{item.get_qtd()} un.")
            c3.write(_formatar_dinheiro(item.get_preco() * item.get_qtd()))
            if c4.button("Remover", key=f"rem_{item.get_id()}"):
                Service.carrinho_remover(st.session_state.usuario_id, item.get_id())
                st.rerun()
        st.divider()
        st.subheader(f"Total: {_formatar_dinheiro(venda.get_total())}")
        if st.button("Confirmar compra", type="primary"):
            try:
                compra = Service.carrinho_comprar(st.session_state.usuario_id)
                st.session_state.mensagem_compra = (
                    f"Compra #{compra.get_id()} realizada com sucesso."
                )
                st.rerun()
            except ValueError as erro:
                st.error(str(erro))


class ComprasUI:
    @staticmethod
    def Main():
        st.title("Minhas compras")
        compras = Service.compras_cliente(st.session_state.usuario_id)
        if not compras:
            st.info("Você ainda não realizou compras.")
            return
        for venda in compras:
            with st.expander(f"Pedido #{venda.get_id()} — {venda.get_data()} — {_formatar_dinheiro(venda.get_total())}"):
                itens = Service.itens_venda(venda.get_id())
                st.dataframe([
                    {"Produto": (ProdutoDAO.Listar_Id(i.get_id_produto()).get_descricao()
                                 if ProdutoDAO.Listar_Id(i.get_id_produto()) else "Produto removido"),
                     "Quantidade": i.get_qtd(), "Preço unitário": _formatar_dinheiro(i.get_preco()),
                     "Subtotal": _formatar_dinheiro(i.get_qtd() * i.get_preco())}
                    for i in itens
                ], use_container_width=True, hide_index=True)


class VendasUI:
    @staticmethod
    def Main():
        st.title("Vendas realizadas")
        vendas = Service.vendas_listar()
        if not vendas:
            st.info("Ainda não existem vendas.")
            return
        clientes = {c.get_id(): c for c in Service.cliente_listar()}
        for venda in vendas:
            cliente = clientes.get(venda.get_id_cliente())
            nome = cliente.get_nome() if cliente else "Cliente não encontrado"
            with st.expander(f"Pedido #{venda.get_id()} — {nome} — {_formatar_dinheiro(venda.get_total())}"):
                st.write(f"Data: {venda.get_data()}")
                itens = Service.itens_venda(venda.get_id())
                st.dataframe([
                    {"Produto": (ProdutoDAO.Listar_Id(i.get_id_produto()).get_descricao()
                                 if ProdutoDAO.Listar_Id(i.get_id_produto()) else "Produto removido"),
                     "Quantidade": i.get_qtd(), "Preço unitário": _formatar_dinheiro(i.get_preco()),
                     "Subtotal": _formatar_dinheiro(i.get_qtd() * i.get_preco())}
                    for i in itens
                ], use_container_width=True, hide_index=True)


class IndexUI:
    @staticmethod
    def Main():
        st.set_page_config(page_title="Comércio Eletrônico", page_icon="🛒",
                           layout="wide")
        if "usuario_id" not in st.session_state:
            st.session_state.usuario_id = None
            st.session_state.perfil = None
            st.session_state.usuario_email = None

        if st.session_state.usuario_id is None:
            AutenticacaoUI.Main()
            return

        usuario = Service.cliente_listar_id(st.session_state.usuario_id)
        if usuario is None:
            st.session_state.clear()
            st.rerun()

        st.sidebar.title("Comércio Eletrônico")
        st.sidebar.write(f"Olá, {usuario.get_nome()}!")
        perfil = st.session_state.perfil

        if perfil == "admin":
            paginas = ["Início", "Clientes", "Categorias", "Produtos",
                       "Reajustar preços", "Vendas"]
        else:
            paginas = ["Produtos", "Carrinho", "Minhas compras"]

        pagina = st.sidebar.radio("Navegação", paginas)
        if st.sidebar.button("Sair do sistema"):
            st.session_state.clear()
            st.rerun()

        if perfil == "admin":
            if pagina == "Início":
                st.title("Área administrativa")
                a, b, c = st.columns(3)
                a.metric("Clientes", len(Service.cliente_listar()))
                b.metric("Categorias", len(Service.categoria_listar()))
                c.metric("Produtos", len(Service.produto_listar()))
            elif pagina == "Clientes":
                ManterClienteUI.Main()
            elif pagina == "Categorias":
                ManterCategoriaUI.Main()
            elif pagina == "Produtos":
                ManterProdutoUI.Main()
            elif pagina == "Reajustar preços":
                ReajustarProdutoUI.Main()
            elif pagina == "Vendas":
                VendasUI.Main()
        else:
            if pagina == "Produtos":
                LojaUI.listar_produtos()
            elif pagina == "Carrinho":
                CarrinhoUI.Main()
            elif pagina == "Minhas compras":
                ComprasUI.Main()


for _dao in (ClienteDAO, CategoriaDAO, ProdutoDAO, VendaDAO, VendaItemDAO):
    _dao.Abrir()

if not any(c.get_email().strip().lower() == "admin"
           for c in ClienteDAO.Listar()):
    _admin = Cliente(Service._proximo_id(ClienteDAO),
                     "Administrador", "admin", "")
    ClienteDAO.Inserir(_admin)

IndexUI.Main()
