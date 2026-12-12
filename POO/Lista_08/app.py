from modelo.cliente import Cliente
from persistencia.cliente_dao import ClienteDAO
from persistencia.entregador_dao import EntregadorDAO
from persistencia.categoria_dao import CategoriaDAO
from persistencia.produto_dao import ProdutoDAO
from persistencia.venda_dao import VendaDAO
from persistencia.venda_item_dao import VendaItemDAO
from persistencia.avaliacao_dao import AvaliacaoDAO
from servico.service import Service
from interface.index_ui import IndexUI


# Carrega os dados persistidos nos arquivos JSON.
for dao in (ClienteDAO, EntregadorDAO, CategoriaDAO, ProdutoDAO, VendaDAO, VendaItemDAO,
            AvaliacaoDAO):
    dao.Abrir()

# Cria a conta administrativa na primeira execução.
if not any(c.get_email().strip().lower() == "admin"
           for c in ClienteDAO.Listar()):
    admin = Cliente(
        Service._proximo_id(ClienteDAO),
        "Administrador",
        "admin",
        ""
    )
    ClienteDAO.Inserir(admin)

IndexUI.Main()
