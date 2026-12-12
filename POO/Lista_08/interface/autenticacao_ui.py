import streamlit as st

from servico.service import Service


class AutenticacaoUI:
    @staticmethod
    def Main():
        st.title("Sistema de Comércio Eletrônico")
        entrar, abrir = st.tabs(["Entrar no sistema", "Abrir conta"])

        with entrar:
            with st.form("login"):
                email = st.text_input("E-mail cadastrado")
                enviar = st.form_submit_button("Entrar")
            if enviar:
                resultado = Service.autenticar(email)
                if resultado is None:
                    st.error("Conta não encontrada. Confira o e-mail ou abra uma conta.")
                else:
                    perfil, usuario = resultado
                    st.session_state.usuario_id = usuario.get_id()
                    st.session_state.usuario_email = usuario.get_email()
                    st.session_state.perfil = perfil
                    st.rerun()

        with abrir:
            st.caption("Cadastre-se para comprar produtos ou para realizar entregas.")
            with st.form("abrir_conta"):
                tipo = st.radio("Tipo de conta", ["Cliente", "Entregador"],
                                horizontal=True)
                nome = st.text_input("Nome completo")
                email_novo = st.text_input("E-mail")
                fone = st.text_input("Telefone")
                criar = st.form_submit_button("Criar conta")
            if criar:
                try:
                    Service.abrir_conta(nome, email_novo, fone, tipo.lower())
                    st.success("Conta criada. Agora entre usando seu e-mail.")
                except ValueError as erro:
                    st.error(str(erro))
