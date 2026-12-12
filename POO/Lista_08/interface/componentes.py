import streamlit as st

from servico.service import Service
from modelo.avaliacao import Avaliacao
from interface.formatacao import (_formatar_dinheiro, _estrelas, _nome_publico,
                                  _formatar_data_iso, _escapar_markdown)


def exibir_imagem_produto(produto, largura=100):
    caminho = Service.produto_caminho_imagem(produto)
    if caminho:
        st.image(caminho, width=largura)
    else:
        st.caption("Sem imagem")


def exibir_resumo_avaliacoes(id_produto):
    media, qtd = Service.produto_media_avaliacoes(id_produto)
    if qtd == 0:
        st.caption("Sem avaliações ainda")
        return
    texto = f"{media:.1f}".replace(".", ",")
    plural = "avaliação" if qtd == 1 else "avaliações"
    st.write(f"{_estrelas(round(media))} **{texto}** ({qtd} {plural})")


def exibir_avaliacoes(id_produto):
    avaliacoes = Service.avaliacoes_produto(id_produto)
    if not avaliacoes:
        return
    with st.expander(f"Ver avaliações ({len(avaliacoes)})"):
        for a in avaliacoes:
            cliente = Service.cliente_listar_id(a.get_id_cliente())
            autor = _nome_publico(cliente.get_nome() if cliente else "")
            st.write(f"{_estrelas(a.get_nota())} **{_escapar_markdown(autor)}** — "
                     f"{_formatar_data_iso(a.get_data())}")
            if a.get_comentario():
                st.write(_escapar_markdown(a.get_comentario()))
            st.divider()


def formulario_avaliacao(id_cliente, produto, chave):
    atual = Service.avaliacao_do_cliente(id_cliente, produto.get_id())
    versao = f"{chave}_{atual.get_data() if atual else 'nova'}"
    if atual:
        st.caption("Sua avaliação — você pode editá-la ou removê-la.")
    else:
        st.caption("Avalie este produto — sua nota e comentário aparecem para outros clientes.")
    with st.form(f"aval_{versao}"):
        nota = st.radio("Nota", list(range(Avaliacao.NOTA_MIN, Avaliacao.NOTA_MAX + 1)),
                        index=(atual.get_nota() - 1) if atual else None,
                        format_func=lambda n: "⭐" * n, horizontal=True,
                        key=f"nota_{versao}")
        comentario = st.text_area("Comentário (opcional)",
                                  value=atual.get_comentario() if atual else "",
                                  max_chars=Avaliacao.TAMANHO_MAX_COMENTARIO,
                                  key=f"coment_{versao}")
        enviar = st.form_submit_button("Atualizar avaliação" if atual else "Enviar avaliação")
    if enviar:
        try:
            Service.avaliacao_salvar(id_cliente, produto.get_id(), nota, comentario)
            st.session_state.mensagem_avaliacao = (
                f"Avaliação de “{produto.get_descricao()}” salva.")
            st.rerun()
        except ValueError as erro:
            st.error(str(erro))
    if atual and st.button("Remover avaliação", key=f"rm_aval_{versao}"):
        Service.avaliacao_remover(id_cliente, produto.get_id())
        st.session_state.mensagem_avaliacao = (
            f"Avaliação de “{produto.get_descricao()}” removida.")
        st.rerun()


def exibir_itens_venda(itens, largura=80, id_avaliador=None):
    if not itens:
        st.caption("Pedido sem itens.")
        return
    for item in itens:
        produto = Service.produto_listar_id(item.get_id_produto())
        nome = produto.get_descricao() if produto else "Produto removido"
        bloco = st.container(border=True) if id_avaliador is not None else st.container()
        with bloco:
            c1, c2, c3, c4, c5 = st.columns([1, 3, 1, 2, 2])
            with c1:
                exibir_imagem_produto(produto, largura)
            c2.write(f"**{nome}**")
            c3.write(f"Qtd: {item.get_qtd()}")
            c4.write(f"Unitário: {_formatar_dinheiro(item.get_preco())}")
            c5.write(f"Subtotal: {_formatar_dinheiro(item.get_qtd() * item.get_preco())}")
            if id_avaliador is not None and produto is not None:
                formulario_avaliacao(id_avaliador, produto, item.get_id())
