import streamlit as st

from servico.service import Service
from interface.formatacao import _formatar_dinheiro
from interface.componentes import exibir_imagem_produto

TIPOS_IMAGEM = ["png", "jpg", "jpeg", "webp", "gif"]


def _arquivo_para_tupla(arquivo):
    """Converte o upload do Streamlit em (nome, bytes) para o Service."""
    if arquivo is None:
        return None
    return arquivo.name, arquivo.getvalue()


class ManterProdutoUI:
    @staticmethod
    def Main():
        st.title("Manter cadastro de produtos")
        operacao = st.radio("Operação", ["Listar", "Inserir", "Atualizar", "Excluir"],
                            horizontal=True)
        produtos = Service.produto_listar()
        categorias = Service.categoria_listar()
        nomes = {c.get_id(): c.get_descricao() for c in categorias}
        if operacao == "Listar":
            if not produtos:
                st.info("Nenhum produto cadastrado.")
            for p in produtos:
                with st.container(border=True):
                    c1, c2, c3, c4, c5 = st.columns([1, 3, 2, 1, 2])
                    with c1:
                        exibir_imagem_produto(p, 80)
                    c2.write(f"**{p.get_descricao()}** (ID {p.get_id()})")
                    c3.write(_formatar_dinheiro(p.get_preco()))
                    c4.write(f"Estoque: {p.get_estoque()}")
                    c5.write(nomes.get(p.get_id_categoria(), "Indefinida"))
        elif operacao == "Inserir":
            if not categorias:
                st.warning("Cadastre uma categoria antes de inserir produtos.")
                return
            with st.form("produto_novo"):
                descricao = st.text_input("Descrição")
                preco = st.number_input("Preço (R$)", min_value=0.0, step=0.5)
                estoque = st.number_input("Estoque", min_value=0, step=1)
                id_categoria = st.selectbox("Categoria", list(nomes),
                                            format_func=lambda x: nomes[x])
                imagem = st.file_uploader("Imagem do produto", type=TIPOS_IMAGEM)
                enviar = st.form_submit_button("Cadastrar")
            if enviar:
                try:
                    p = Service.produto_inserir(descricao, preco, int(estoque),
                                                id_categoria, _arquivo_para_tupla(imagem))
                    st.success(f"Produto cadastrado. ID: {p.get_id()}")
                except ValueError as erro:
                    st.error(str(erro))
        elif operacao == "Atualizar":
            if not produtos or not categorias:
                st.info("Cadastre produtos e categorias antes de atualizar.")
                return
            opcoes = {f"{p.get_id()} - {p.get_descricao()}": p.get_id() for p in produtos}
            escolha = st.selectbox("Produto", list(opcoes))
            id_produto = opcoes[escolha]
            atual = Service.produto_listar_id(id_produto)
            ids = list(nomes)
            indice = ids.index(atual.get_id_categoria()) if atual.get_id_categoria() in ids else 0
            st.write("Imagem atual:")
            exibir_imagem_produto(atual, 150)
            with st.form("produto_editar"):
                descricao = st.text_input("Descrição", atual.get_descricao())
                preco = st.number_input("Preço (R$)", min_value=0.0,
                                        value=float(atual.get_preco()), step=0.5)
                estoque = st.number_input("Estoque", min_value=0,
                                          value=int(atual.get_estoque()), step=1)
                id_categoria = st.selectbox("Categoria", ids, index=indice,
                                            format_func=lambda x: nomes[x])
                imagem = st.file_uploader("Nova imagem (opcional)", type=TIPOS_IMAGEM)
                enviar = st.form_submit_button("Salvar")
            if enviar:
                try:
                    Service.produto_atualizar(id_produto, descricao, preco,
                                              int(estoque), id_categoria,
                                              _arquivo_para_tupla(imagem))
                    st.success("Produto atualizado.")
                except ValueError as erro:
                    st.error(str(erro))
        else:
            if not produtos:
                st.info("Nenhum produto cadastrado.")
                return
            opcoes = {f"{p.get_id()} - {p.get_descricao()}": p.get_id() for p in produtos}
            escolha = st.selectbox("Produto", list(opcoes))
            if st.button("Excluir produto", type="primary"):
                try:
                    Service.produto_excluir(opcoes[escolha])
                    st.success("Produto excluído.")
                except ValueError as erro:
                    st.error(str(erro))
