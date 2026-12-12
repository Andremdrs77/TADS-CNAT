import streamlit as st

from servico.service import Service


class PerfilUI:
    @staticmethod
    def Main():
        st.title("Meu perfil")
        mensagem = st.session_state.pop("mensagem_perfil", None)
        if mensagem:
            st.success(mensagem)
        perfil = st.session_state.perfil
        id_usuario = st.session_state.usuario_id
        atual = Service.usuario_listar_id(perfil, id_usuario)
        st.caption(f"Tipo de conta: {perfil.capitalize()} | ID: {atual.get_id()}")
        with st.form("perfil"):
            nome = st.text_input("Nome", atual.get_nome())
            email = st.text_input("E-mail", atual.get_email())
            fone = st.text_input("Telefone", atual.get_fone())
            salvar = st.form_submit_button("Salvar alterações")
        if salvar:
            try:
                Service.perfil_atualizar(perfil, id_usuario, nome, email, fone)
                st.session_state.usuario_email = email.strip()
                st.session_state.mensagem_perfil = "Dados atualizados."
                st.rerun()
            except ValueError as erro:
                st.error(str(erro))
