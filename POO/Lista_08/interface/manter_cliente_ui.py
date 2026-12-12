import streamlit as st

from servico.service import Service


class ManterClienteUI:
    @staticmethod
    def Main():
        st.title("Manter cadastro de clientes")
        operacao = st.radio("Operação", ["Listar", "Inserir", "Atualizar", "Excluir"],
                            horizontal=True)
        clientes = Service.cliente_listar()
        if operacao == "Listar":
            if clientes:
                st.dataframe([{"ID": c.get_id(), "Nome": c.get_nome(),
                               "E-mail": c.get_email(), "Telefone": c.get_fone()}
                              for c in clientes], use_container_width=True, hide_index=True)
            else:
                st.info("Nenhum cliente cadastrado.")
        elif operacao == "Inserir":
            with st.form("cliente_novo"):
                nome = st.text_input("Nome")
                email = st.text_input("E-mail")
                fone = st.text_input("Telefone")
                enviar = st.form_submit_button("Cadastrar")
            if enviar:
                try:
                    c = Service.abrir_conta(nome, email, fone)
                    st.success(f"Cliente cadastrado. ID: {c.get_id()}")
                except ValueError as erro:
                    st.error(str(erro))
        elif operacao == "Atualizar":
            if not clientes:
                st.info("Nenhum cliente cadastrado.")
                return
            id_cliente = st.selectbox("Cliente", [c.get_id() for c in clientes])
            atual = Service.cliente_listar_id(id_cliente)
            with st.form("cliente_editar"):
                nome = st.text_input("Nome", atual.get_nome())
                email = st.text_input("E-mail", atual.get_email())
                fone = st.text_input("Telefone", atual.get_fone())
                enviar = st.form_submit_button("Salvar alterações")
            if enviar:
                try:
                    Service.cliente_atualizar(id_cliente, nome, email, fone)
                    st.success("Cliente atualizado.")
                except ValueError as erro:
                    st.error(str(erro))
        else:
            if not clientes:
                st.info("Nenhum cliente cadastrado.")
                return
            opcoes = {f"{c.get_id()} - {c.get_nome()}": c.get_id() for c in clientes}
            escolha = st.selectbox("Cliente", list(opcoes))
            if st.button("Excluir cliente", type="primary"):
                try:
                    Service.cliente_excluir(opcoes[escolha])
                    st.success("Cliente excluído.")
                except ValueError as erro:
                    st.error(str(erro))

