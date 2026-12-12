import streamlit as st

from servico.service import Service
from interface.formatacao import _formatar_dinheiro
from interface.componentes import (exibir_imagem_produto,
                                   exibir_resumo_avaliacoes, exibir_avaliacoes)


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
                c0, c1, c2, c3 = st.columns([2, 3, 2, 2])
                with c0:
                    exibir_imagem_produto(p, 150)
                c1.subheader(p.get_descricao())
                c1.caption(categorias.get(p.get_id_categoria(), ""))
                with c1:
                    exibir_resumo_avaliacoes(p.get_id())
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
                exibir_avaliacoes(p.get_id())
