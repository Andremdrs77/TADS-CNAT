import streamlit as st

from servico.service import Service
from modelo.venda import Venda
from interface.formatacao import _formatar_dinheiro, _rotulo_situacao
from interface.componentes import exibir_itens_venda


class ComprasUI:
    @staticmethod
    def Main():
        st.title("Minhas compras")
        mensagem = st.session_state.pop("mensagem_avaliacao", None)
        if mensagem:
            st.success(mensagem)
        compras = Service.compras_cliente(st.session_state.usuario_id)
        if not compras:
            st.info("Você ainda não realizou compras.")
            return
        for venda in compras:
            titulo = (f"Pedido #{venda.get_id()} — {venda.get_data()} — "
                      f"{_formatar_dinheiro(venda.get_total())} — "
                      f"{_rotulo_situacao(venda.get_situacao())}")
            with st.expander(titulo):
                st.write(f"**Data:** {venda.get_data()}")
                st.write(f"**Total:** {_formatar_dinheiro(venda.get_total())}")
                st.write(f"**Situação:** {_rotulo_situacao(venda.get_situacao())}")
                entregador = Service.entregador_listar_id(venda.get_id_entregador())
                if entregador:
                    st.write(f"**Entregador:** {entregador.get_nome()}")
                st.divider()
                entregue = venda.get_situacao() == Venda.ENTREGUE
                if not entregue:
                    st.caption("Você poderá avaliar os produtos depois que o pedido for entregue.")
                exibir_itens_venda(
                    Service.itens_venda(venda.get_id()),
                    id_avaliador=st.session_state.usuario_id if entregue else None
                )
