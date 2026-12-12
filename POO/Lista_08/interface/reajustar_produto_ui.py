import streamlit as st

from servico.service import Service
from interface.formatacao import _formatar_dinheiro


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

