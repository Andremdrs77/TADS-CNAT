import streamlit as st

from servico.service import Service
from modelo.venda import Venda
from interface.formatacao import _formatar_dinheiro, _rotulo_situacao
from interface.componentes import exibir_itens_venda


def _dados_pedido(venda):
    cliente = Service.cliente_listar_id(venda.get_id_cliente())
    st.write(f"**Data:** {venda.get_data()}")
    st.write(f"**Total:** {_formatar_dinheiro(venda.get_total())}")
    st.write(f"**Situação:** {_rotulo_situacao(venda.get_situacao())}")
    if cliente:
        st.write(f"**Cliente:** {cliente.get_nome()} — {cliente.get_fone()}")
    st.divider()
    exibir_itens_venda(Service.itens_venda(venda.get_id()))


class EntregasUI:
    @staticmethod
    def Main():
        """Visualizar minhas entregas."""
        st.title("Minhas entregas")
        entregas = Service.entregas_entregador(st.session_state.usuario_id)
        if not entregas:
            st.info("Você ainda não recebeu entregas.")
            return
        for venda in entregas:
            titulo = (f"Pedido #{venda.get_id()} — "
                      f"{_formatar_dinheiro(venda.get_total())} — "
                      f"{_rotulo_situacao(venda.get_situacao())}")
            with st.expander(titulo):
                _dados_pedido(venda)


class ConfirmarEntregaUI:
    @staticmethod
    def Main():
        st.title("Confirmar entrega")
        mensagem = st.session_state.pop("mensagem_entrega", None)
        if mensagem:
            st.success(mensagem)
        pendentes = [v for v in Service.entregas_entregador(st.session_state.usuario_id)
                     if v.get_situacao() == Venda.ENVIADO]
        if not pendentes:
            st.info("Não há entregas pendentes de confirmação.")
            return
        for venda in pendentes:
            with st.container(border=True):
                st.subheader(f"Pedido #{venda.get_id()}")
                _dados_pedido(venda)
                if st.button("Confirmar entrega", key=f"conf_{venda.get_id()}",
                             type="primary"):
                    try:
                        Service.confirmar_entrega(st.session_state.usuario_id,
                                                  venda.get_id())
                        st.session_state.mensagem_entrega = (
                            f"Entrega do pedido #{venda.get_id()} confirmada."
                        )
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))
