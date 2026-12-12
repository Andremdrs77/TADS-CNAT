from datetime import datetime

from modelo.cliente import Cliente
from modelo.entregador import Entregador
from modelo.categoria import Categoria
from modelo.produto import Produto
from modelo.venda import Venda
from modelo.venda_item import VendaItem
from modelo.avaliacao import Avaliacao

from persistencia.cliente_dao import ClienteDAO
from persistencia.entregador_dao import EntregadorDAO
from persistencia.categoria_dao import CategoriaDAO
from persistencia.produto_dao import ProdutoDAO
from persistencia.venda_dao import VendaDAO
from persistencia.venda_item_dao import VendaItemDAO
from persistencia.avaliacao_dao import AvaliacaoDAO
from persistencia.imagem_arquivo import ImagemArquivo


class Service:
    @staticmethod
    def _proximo_id(dao):
        objetos = dao.Listar()
        return max((obj.get_id() for obj in objetos), default=0) + 1

    # ------------------------------------------------------------------
    # Autenticação, abertura de conta e perfil
    # ------------------------------------------------------------------
    @staticmethod
    def _email_em_uso(email, ignorar_dao=None, ignorar_id=None):
        """O e-mail é único entre clientes e entregadores."""
        email = email.strip().lower()
        for dao in (ClienteDAO, EntregadorDAO):
            for usuario in dao.Listar():
                if dao is ignorar_dao and usuario.get_id() == ignorar_id:
                    continue
                if usuario.get_email().strip().lower() == email:
                    return True
        return False

    @staticmethod
    def autenticar(email):
        """Retorna (perfil, usuario) ou None. Perfil: admin, cliente ou entregador."""
        email = email.strip().lower()
        for cliente in ClienteDAO.Listar():
            if cliente.get_email().strip().lower() == email:
                return ("admin" if email == "admin" else "cliente"), cliente
        for entregador in EntregadorDAO.Listar():
            if entregador.get_email().strip().lower() == email:
                return "entregador", entregador
        return None

    @staticmethod
    def usuario_listar_id(perfil, id):
        if perfil == "entregador":
            return EntregadorDAO.Listar_Id(id)
        return ClienteDAO.Listar_Id(id)

    @staticmethod
    def abrir_conta(nome, email, fone, tipo="cliente"):
        if not nome.strip() or not email.strip() or not fone.strip():
            raise ValueError("Preencha todos os campos.")
        if email.strip().lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado ao administrador.")
        if Service._email_em_uso(email):
            raise ValueError("Já existe uma conta com esse e-mail.")
        if tipo == "entregador":
            return Service.entregador_inserir(nome.strip(), email.strip(), fone.strip())
        return Service.cliente_inserir(nome.strip(), email.strip(), fone.strip())

    @staticmethod
    def perfil_atualizar(perfil, id, nome, email, fone):
        """Permite que cliente ou entregador altere os próprios dados."""
        if not fone.strip():
            raise ValueError("Preencha todos os campos.")
        if perfil == "entregador":
            ok = Service.entregador_atualizar(id, nome, email, fone.strip())
        else:
            ok = Service.cliente_atualizar(id, nome, email, fone.strip())
        if not ok:
            raise ValueError("Usuário não encontrado.")
        return ok

    # ------------------------------------------------------------------
    # Clientes
    # ------------------------------------------------------------------
    @staticmethod
    def cliente_inserir(nome, email, fone):
        if Service._email_em_uso(email):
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
        atual = ClienteDAO.Listar_Id(id)
        if atual is None:
            return False
        eh_admin = atual.get_email().strip().lower() == "admin"
        novo_admin = email.strip().lower() == "admin"
        if eh_admin and not novo_admin:
            raise ValueError("O e-mail do administrador não pode ser alterado.")
        if novo_admin and not eh_admin:
            raise ValueError("O e-mail 'admin' é reservado ao administrador.")
        if Service._email_em_uso(email, ClienteDAO, id):
            raise ValueError("Esse e-mail já está cadastrado.")
        return ClienteDAO.Atualizar(Cliente(id, nome.strip(), email.strip(), fone))

    @staticmethod
    def cliente_excluir(id):
        atual = ClienteDAO.Listar_Id(id)
        if atual is not None and atual.get_email().strip().lower() == "admin":
            raise ValueError("A conta do administrador não pode ser excluída.")
        if any(v.get_id_cliente() == id for v in VendaDAO.Listar()):
            raise ValueError("Não é possível excluir cliente que possui carrinho ou vendas cadastradas.")
        return ClienteDAO.Excluir(id)

    # ------------------------------------------------------------------
    # Entregadores
    # ------------------------------------------------------------------
    @staticmethod
    def entregador_inserir(nome, email, fone):
        if email.strip().lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado ao administrador.")
        if Service._email_em_uso(email):
            raise ValueError("Já existe uma conta com esse e-mail.")
        obj = Entregador(Service._proximo_id(EntregadorDAO), nome, email, fone)
        EntregadorDAO.Inserir(obj)
        return obj

    @staticmethod
    def entregador_listar():
        return EntregadorDAO.Listar()

    @staticmethod
    def entregador_listar_id(id):
        return EntregadorDAO.Listar_Id(id)

    @staticmethod
    def entregador_atualizar(id, nome, email, fone):
        if not nome.strip() or not email.strip():
            raise ValueError("Nome e e-mail não podem ficar vazios.")
        if EntregadorDAO.Listar_Id(id) is None:
            return False
        if email.strip().lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado ao administrador.")
        if Service._email_em_uso(email, EntregadorDAO, id):
            raise ValueError("Esse e-mail já está cadastrado.")
        return EntregadorDAO.Atualizar(Entregador(id, nome.strip(), email.strip(), fone))

    @staticmethod
    def entregador_excluir(id):
        if any(v.get_id_entregador() == id for v in VendaDAO.Listar()):
            raise ValueError("Não é possível excluir entregador que possui entregas atribuídas.")
        return EntregadorDAO.Excluir(id)

    # ------------------------------------------------------------------
    # Categorias
    # ------------------------------------------------------------------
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

    # ------------------------------------------------------------------
    # Produtos (com imagem)
    # ------------------------------------------------------------------
    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria, imagem=None):
        """`imagem` é opcional: uma tupla (nome_do_arquivo, bytes)."""
        if any(p.get_descricao().strip().lower() == descricao.strip().lower()
               for p in ProdutoDAO.Listar()):
            raise ValueError("Já existe um produto com essa descrição.")
        if CategoriaDAO.Listar_Id(id_categoria) is None:
            raise ValueError("Categoria não encontrada.")
        if preco < 0 or estoque < 0:
            raise ValueError("Preço e estoque não podem ser negativos.")
        id_novo = Service._proximo_id(ProdutoDAO)
        obj = Produto(id_novo, descricao, preco, estoque, id_categoria)
        if imagem is not None:
            obj.set_imagem(ImagemArquivo.salvar(id_novo, imagem[0], imagem[1]))
        ProdutoDAO.Inserir(obj)
        return obj

    @staticmethod
    def produto_listar():
        return ProdutoDAO.Listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO.Listar_Id(id)

    @staticmethod
    def produto_caminho_imagem(produto):
        """Caminho do arquivo de imagem do produto, ou None se não houver."""
        if produto is None:
            return None
        return ImagemArquivo.caminho(produto.get_imagem())

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria, imagem=None):
        """Se `imagem` for None, a imagem atual do produto é mantida."""
        if any(p.get_id() != id and p.get_descricao().strip().lower() == descricao.strip().lower()
               for p in ProdutoDAO.Listar()):
            raise ValueError("Já existe um produto com essa descrição.")
        atual = ProdutoDAO.Listar_Id(id)
        if atual is None:
            return False
        if CategoriaDAO.Listar_Id(id_categoria) is None:
            raise ValueError("Categoria não encontrada.")
        if preco < 0 or estoque < 0:
            raise ValueError("Preço e estoque não podem ser negativos.")
        nome_imagem = atual.get_imagem()
        if imagem is not None:
            nome_imagem = ImagemArquivo.salvar(id, imagem[0], imagem[1])
        return ProdutoDAO.Atualizar(
            Produto(id, descricao, preco, estoque, id_categoria, nome_imagem)
        )

    @staticmethod
    def produto_excluir(id):
        if any(i.get_id_produto() == id for i in VendaItemDAO.Listar()):
            raise ValueError("Não é possível excluir produto incluído em carrinho ou venda.")
        produto = ProdutoDAO.Listar_Id(id)
        excluido = ProdutoDAO.Excluir(id)
        if excluido and produto is not None:
            ImagemArquivo.excluir(produto.get_imagem())
        return excluido

    @staticmethod
    def produto_reajustar(percentual):
        if percentual == 0:
            raise ValueError("O percentual de reajuste não pode ser zero.")
        if percentual <= -100:
            raise ValueError("O percentual deve ser maior que -100%.")
        for produto in ProdutoDAO.Listar():
            produto.set_preco(round(produto.get_preco() * (1 + percentual / 100), 2))
            ProdutoDAO.Atualizar(produto)

    # ------------------------------------------------------------------
    # Carrinho e compras
    # ------------------------------------------------------------------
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
        venda.set_situacao(Venda.REALIZADO)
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

    # ------------------------------------------------------------------
    # Entregas
    # ------------------------------------------------------------------
    @staticmethod
    def vendas_para_distribuir():
        """Pedidos realizados que ainda não foram entregues a um entregador."""
        return [v for v in Service.vendas_listar()
                if v.get_situacao() == Venda.REALIZADO]

    @staticmethod
    def distribuir_entrega(ids_vendas, id_entregador):
        if not ids_vendas:
            raise ValueError("Selecione ao menos um pedido.")
        if EntregadorDAO.Listar_Id(id_entregador) is None:
            raise ValueError("Entregador não encontrado.")
        vendas = []
        for id_venda in ids_vendas:
            venda = VendaDAO.Listar_Id(id_venda)
            if (venda is None or venda.get_carrinho()
                    or venda.get_situacao() != Venda.REALIZADO):
                raise ValueError(f"O pedido #{id_venda} não está disponível para distribuição.")
            vendas.append(venda)
        for venda in vendas:
            venda.set_id_entregador(id_entregador)
            venda.set_situacao(Venda.ENVIADO)
            VendaDAO.Atualizar(venda)
        return vendas

    @staticmethod
    def entregas_entregador(id_entregador):
        return [v for v in Service.vendas_listar()
                if v.get_id_entregador() == id_entregador]

    @staticmethod
    def confirmar_entrega(id_entregador, id_venda):
        venda = VendaDAO.Listar_Id(id_venda)
        if venda is None or venda.get_id_entregador() != id_entregador:
            raise ValueError("Esse pedido não está atribuído a você.")
        if venda.get_situacao() != Venda.ENVIADO:
            raise ValueError("Só é possível confirmar pedidos que estão como enviados.")
        venda.set_situacao(Venda.ENTREGUE)
        VendaDAO.Atualizar(venda)
        return venda

    # ------------------------------------------------------------------
    # Avaliações de produtos
    # ------------------------------------------------------------------
    @staticmethod
    def cliente_pode_avaliar(id_cliente, id_produto):
        """O cliente só avalia produtos de pedidos que já foram entregues."""
        for venda in Service.compras_cliente(id_cliente):
            if venda.get_situacao() != Venda.ENTREGUE:
                continue
            if any(i.get_id_produto() == id_produto
                   for i in Service.itens_venda(venda.get_id())):
                return True
        return False

    @staticmethod
    def avaliacao_do_cliente(id_cliente, id_produto):
        return next((a for a in AvaliacaoDAO.Listar()
                     if a.get_id_cliente() == id_cliente
                     and a.get_id_produto() == id_produto), None)

    @staticmethod
    def avaliacao_salvar(id_cliente, id_produto, nota, comentario=""):
        """Cria a avaliação do cliente para o produto ou atualiza a existente."""
        if ProdutoDAO.Listar_Id(id_produto) is None:
            raise ValueError("Produto não encontrado.")
        if not Service.cliente_pode_avaliar(id_cliente, id_produto):
            raise ValueError("Você só pode avaliar produtos de pedidos já entregues.")
        agora = datetime.now().isoformat(timespec="seconds")
        existente = Service.avaliacao_do_cliente(id_cliente, id_produto)
        if existente is not None:
            nova = Avaliacao(existente.get_id(), id_cliente, id_produto,
                             nota, comentario, agora)
            AvaliacaoDAO.Atualizar(nova)
            return nova
        nova = Avaliacao(Service._proximo_id(AvaliacaoDAO), id_cliente,
                         id_produto, nota, comentario, agora)
        AvaliacaoDAO.Inserir(nova)
        return nova

    @staticmethod
    def avaliacao_remover(id_cliente, id_produto):
        existente = Service.avaliacao_do_cliente(id_cliente, id_produto)
        if existente is None:
            return False
        return AvaliacaoDAO.Excluir(existente.get_id())

    @staticmethod
    def avaliacoes_produto(id_produto):
        """Avaliações do produto, das mais recentes para as mais antigas."""
        lista = [a for a in AvaliacaoDAO.Listar()
                 if a.get_id_produto() == id_produto]
        return sorted(lista, key=lambda a: (a.get_data(), a.get_id()), reverse=True)

    @staticmethod
    def produto_media_avaliacoes(id_produto):
        """Retorna (média, quantidade). A média é None se não houver avaliações."""
        notas = [a.get_nota() for a in AvaliacaoDAO.Listar()
                 if a.get_id_produto() == id_produto]
        if not notas:
            return None, 0
        return round(sum(notas) / len(notas), 1), len(notas)
