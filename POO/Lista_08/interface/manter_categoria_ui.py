import streamlit as st

from servico.service import Service


class ManterCategoriaUI:
    @staticmethod
    def Main():
        st.title("Manter cadastro de categorias")
        operacao = st.radio("Operação", ["Listar", "Inserir", "Atualizar", "Excluir"],
                            horizontal=True)
        categorias = Service.categoria_listar()
        if operacao == "Listar":
            st.dataframe([{"ID": c.get_id(), "Descrição": c.get_descricao()}
                          for c in categorias], use_container_width=True, hide_index=True)
            if not categorias:
                st.info("Nenhuma categoria cadastrada.")
        elif operacao == "Inserir":
            with st.form("categoria_nova"):
                descricao = st.text_input("Descrição")
                enviar = st.form_submit_button("Cadastrar")
            if enviar:
                try:
                    c = Service.categoria_inserir(descricao)
                    st.success(f"Categoria cadastrada. ID: {c.get_id()}")
                except ValueError as erro:
                    st.error(str(erro))
        elif operacao == "Atualizar":
            if not categorias:
                st.info("Nenhuma categoria cadastrada.")
                return
            id_categoria = st.selectbox("Categoria", [c.get_id() for c in categorias])
            atual = Service.categoria_listar_id(id_categoria)
            with st.form("categoria_editar"):
                descricao = st.text_input("Descrição", atual.get_descricao())
                enviar = st.form_submit_button("Salvar")
            if enviar:
                try:
                    Service.categoria_atualizar(id_categoria, descricao)
                    st.success("Categoria atualizada.")
                except ValueError as erro:
                    st.error(str(erro))
        else:
            if not categorias:
                st.info("Nenhuma categoria cadastrada.")
                return
            opcoes = {f"{c.get_id()} - {c.get_descricao()}": c.get_id() for c in categorias}
            escolha = st.selectbox("Categoria", list(opcoes))
            if st.button("Excluir categoria", type="primary"):
                try:
                    Service.categoria_excluir(opcoes[escolha])
                    st.success("Categoria excluída.")
                except ValueError as erro:
                    st.error(str(erro))

