import streamlit as st

from servico.service import Service

from interface.autenticacao_ui import AutenticacaoUI
from interface.manter_cliente_ui import ManterClienteUI
from interface.manter_entregador_ui import ManterEntregadorUI
from interface.manter_categoria_ui import ManterCategoriaUI
from interface.manter_produto_ui import ManterProdutoUI
from interface.reajustar_produto_ui import ReajustarProdutoUI
from interface.distribuir_entrega_ui import DistribuirEntregaUI
from interface.loja_ui import LojaUI
from interface.carrinho_ui import CarrinhoUI
from interface.compras_ui import ComprasUI
from interface.vendas_ui import VendasUI
from interface.perfil_ui import PerfilUI
from interface.entregas_ui import EntregasUI, ConfirmarEntregaUI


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

        perfil = st.session_state.perfil
        usuario = Service.usuario_listar_id(perfil, st.session_state.usuario_id)
        if usuario is None:
            st.session_state.clear()
            st.rerun()

        st.sidebar.title("Comércio Eletrônico")
        st.sidebar.write(f"Olá, {usuario.get_nome()}!")
        st.sidebar.caption(f"Perfil: {perfil.capitalize()}")

        if perfil == "admin":
            paginas = ["Início", "Clientes", "Entregadores", "Categorias",
                       "Produtos", "Reajustar preços", "Distribuir entregas",
                       "Vendas"]
        elif perfil == "entregador":
            paginas = ["Minhas entregas", "Confirmar entrega", "Meu perfil"]
        else:
            paginas = ["Produtos", "Carrinho", "Minhas compras", "Meu perfil"]

        pagina = st.sidebar.radio("Navegação", paginas)
        if st.sidebar.button("Sair do sistema"):
            st.session_state.clear()
            st.rerun()

        if perfil == "admin":
            if pagina == "Início":
                st.title("Área administrativa")
                a, b, c, d = st.columns(4)
                a.metric("Clientes", len(Service.cliente_listar()))
                b.metric("Entregadores", len(Service.entregador_listar()))
                c.metric("Categorias", len(Service.categoria_listar()))
                d.metric("Produtos", len(Service.produto_listar()))
            elif pagina == "Clientes":
                ManterClienteUI.Main()
            elif pagina == "Entregadores":
                ManterEntregadorUI.Main()
            elif pagina == "Categorias":
                ManterCategoriaUI.Main()
            elif pagina == "Produtos":
                ManterProdutoUI.Main()
            elif pagina == "Reajustar preços":
                ReajustarProdutoUI.Main()
            elif pagina == "Distribuir entregas":
                DistribuirEntregaUI.Main()
            elif pagina == "Vendas":
                VendasUI.Main()
        elif perfil == "entregador":
            if pagina == "Minhas entregas":
                EntregasUI.Main()
            elif pagina == "Confirmar entrega":
                ConfirmarEntregaUI.Main()
            elif pagina == "Meu perfil":
                PerfilUI.Main()
        else:
            if pagina == "Produtos":
                LojaUI.listar_produtos()
            elif pagina == "Carrinho":
                CarrinhoUI.Main()
            elif pagina == "Minhas compras":
                ComprasUI.Main()
            elif pagina == "Meu perfil":
                PerfilUI.Main()
