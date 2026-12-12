import streamlit as st

from servico.service import Service
from interface.formatacao import _formatar_dinheiro
from interface.componentes import exibir_imagem_produto


class CarrinhoUI:
    @staticmethod
    def Main():
        st.title("Meu carrinho")
        # Exibe a mensagem de compra guardada antes do st.rerun()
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
            c0, c1, c2, c3, c4 = st.columns([1, 3, 1, 1, 1])
            with c0:
                exibir_imagem_produto(produto, 80)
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
