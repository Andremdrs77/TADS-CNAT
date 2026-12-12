import streamlit as st

from servico.service import Service
from modelo.venda import Venda
from interface.formatacao import _formatar_dinheiro, _rotulo_situacao
from interface.componentes import exibir_itens_venda


class VendasUI:
    @staticmethod
    def Main():
        st.title("Vendas realizadas")
        vendas = Service.vendas_listar()
        if not vendas:
            st.info("Ainda não existem vendas.")
            return
        filtro = st.selectbox("Situação", ["Todas"] + list(Venda.SITUACOES))
        if filtro != "Todas":
            vendas = [v for v in vendas if v.get_situacao() == filtro]
            if not vendas:
                st.info("Nenhum pedido nessa situação.")
                return
        clientes = {c.get_id(): c for c in Service.cliente_listar()}
        for venda in vendas:
            cliente = clientes.get(venda.get_id_cliente())
            nome = cliente.get_nome() if cliente else "Cliente não encontrado"
            titulo = (f"Pedido #{venda.get_id()} — {nome} — "
                      f"{_formatar_dinheiro(venda.get_total())} — "
                      f"{_rotulo_situacao(venda.get_situacao())}")
            with st.expander(titulo):
                st.write(f"**Data:** {venda.get_data()}")
                st.write(f"**Situação:** {_rotulo_situacao(venda.get_situacao())}")
                entregador = Service.entregador_listar_id(venda.get_id_entregador())
                st.write(f"**Entregador:** {entregador.get_nome() if entregador else 'Não atribuído'}")
                st.divider()
                exibir_itens_venda(Service.itens_venda(venda.get_id()))
