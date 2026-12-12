import streamlit as st

from servico.service import Service
from interface.formatacao import _formatar_dinheiro, _rotulo_situacao


class DistribuirEntregaUI:
    @staticmethod
    def Main():
        st.title("Distribuir entregas")
        mensagem = st.session_state.pop("mensagem_distribuicao", None)
        if mensagem:
            st.success(mensagem)

        pendentes = Service.vendas_para_distribuir()
        entregadores = Service.entregador_listar()
        clientes = {c.get_id(): c.get_nome() for c in Service.cliente_listar()}

        if not pendentes:
            st.info("Não há pedidos aguardando distribuição.")
        elif not entregadores:
            st.warning("Cadastre ao menos um entregador para distribuir pedidos.")
        else:
            rotulos = {
                v.get_id(): (f"Pedido #{v.get_id()} — "
                             f"{clientes.get(v.get_id_cliente(), 'Cliente não encontrado')} — "
                             f"{_formatar_dinheiro(v.get_total())}")
                for v in pendentes
            }
            nomes = {e.get_id(): f"{e.get_id()} - {e.get_nome()}" for e in entregadores}
            with st.form("distribuir"):
                escolhidos = st.multiselect("Pedidos a entregar", list(rotulos),
                                            format_func=lambda x: rotulos[x])
                id_entregador = st.selectbox("Entregador", list(nomes),
                                             format_func=lambda x: nomes[x])
                enviar = st.form_submit_button("Distribuir")
            if enviar:
                try:
                    Service.distribuir_entrega(escolhidos, id_entregador)
                    st.session_state.mensagem_distribuicao = (
                        f"{len(escolhidos)} pedido(s) enviado(s) para {nomes[id_entregador]}."
                    )
                    st.rerun()
                except ValueError as erro:
                    st.error(str(erro))

        distribuidos = [v for v in Service.vendas_listar() if v.get_id_entregador()]
        if distribuidos:
            st.subheader("Pedidos já distribuídos")
            st.dataframe([
                {"Pedido": v.get_id(),
                 "Cliente": clientes.get(v.get_id_cliente(), "Cliente não encontrado"),
                 "Total": _formatar_dinheiro(v.get_total()),
                 "Entregador": (Service.entregador_listar_id(v.get_id_entregador()).get_nome()
                                if Service.entregador_listar_id(v.get_id_entregador())
                                else "Entregador removido"),
                 "Situação": _rotulo_situacao(v.get_situacao())}
                for v in distribuidos
            ], use_container_width=True, hide_index=True)
