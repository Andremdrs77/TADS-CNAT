import streamlit as st

from servico.service import Service
from interface.formatacao import _formatar_dinheiro


def exibir_imagem_produto(produto, largura=100):
    caminho = Service.produto_caminho_imagem(produto)
    if caminho:
        st.image(caminho, width=largura)
    else:
        st.caption("Sem imagem")


def exibir_itens_venda(itens, largura=80):
    """Mostra cada item (imagem, produto, quantidade, preço e subtotal)."""
    if not itens:
        st.caption("Pedido sem itens.")
        return
    for item in itens:
        produto = Service.produto_listar_id(item.get_id_produto())
        nome = produto.get_descricao() if produto else "Produto removido"
        c1, c2, c3, c4, c5 = st.columns([1, 3, 1, 2, 2])
        with c1:
            exibir_imagem_produto(produto, largura)
        c2.write(f"**{nome}**")
        c3.write(f"Qtd: {item.get_qtd()}")
        c4.write(f"Unitário: {_formatar_dinheiro(item.get_preco())}")
        c5.write(f"Subtotal: {_formatar_dinheiro(item.get_qtd() * item.get_preco())}")
