import streamlit as st

from servico.service import Service


class ManterEntregadorUI:
    @staticmethod
    def Main():
        st.title("Manter cadastro de entregadores")
        operacao = st.radio("Operação", ["Listar", "Inserir", "Atualizar", "Excluir"],
                            horizontal=True)
        entregadores = Service.entregador_listar()
        if operacao == "Listar":
            if entregadores:
                st.dataframe([{"ID": e.get_id(), "Nome": e.get_nome(),
                               "E-mail": e.get_email(), "Telefone": e.get_fone()}
                              for e in entregadores], use_container_width=True, hide_index=True)
            else:
                st.info("Nenhum entregador cadastrado.")
        elif operacao == "Inserir":
            with st.form("entregador_novo"):
                nome = st.text_input("Nome")
                email = st.text_input("E-mail")
                fone = st.text_input("Telefone")
                enviar = st.form_submit_button("Cadastrar")
            if enviar:
                try:
                    e = Service.abrir_conta(nome, email, fone, "entregador")
                    st.success(f"Entregador cadastrado. ID: {e.get_id()}")
                except ValueError as erro:
                    st.error(str(erro))
        elif operacao == "Atualizar":
            if not entregadores:
                st.info("Nenhum entregador cadastrado.")
                return
            opcoes = {f"{e.get_id()} - {e.get_nome()}": e.get_id() for e in entregadores}
            escolha = st.selectbox("Entregador", list(opcoes))
            id_entregador = opcoes[escolha]
            atual = Service.entregador_listar_id(id_entregador)
            with st.form("entregador_editar"):
                nome = st.text_input("Nome", atual.get_nome())
                email = st.text_input("E-mail", atual.get_email())
                fone = st.text_input("Telefone", atual.get_fone())
                enviar = st.form_submit_button("Salvar alterações")
            if enviar:
                try:
                    Service.entregador_atualizar(id_entregador, nome, email, fone)
                    st.success("Entregador atualizado.")
                except ValueError as erro:
                    st.error(str(erro))
        else:
            if not entregadores:
                st.info("Nenhum entregador cadastrado.")
                return
            opcoes = {f"{e.get_id()} - {e.get_nome()}": e.get_id() for e in entregadores}
            escolha = st.selectbox("Entregador", list(opcoes))
            if st.button("Excluir entregador", type="primary"):
                try:
                    Service.entregador_excluir(opcoes[escolha])
                    st.success("Entregador excluído.")
                except ValueError as erro:
                    st.error(str(erro))
