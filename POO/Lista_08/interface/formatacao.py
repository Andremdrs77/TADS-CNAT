def _formatar_dinheiro(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


def _rotulo_situacao(situacao):
    icones = {
        "Pedido realizado": "🟡",
        "Pedido enviado": "🚚",
        "Pedido entregue": "✅",
    }
    return f"{icones.get(situacao, '')} {situacao}".strip()


def _estrelas(nota):
    nota = max(0, min(5, int(nota)))
    return f":orange[{'★' * nota}]{'☆' * (5 - nota)}" if nota else "☆☆☆☆☆"


def _nome_publico(nome):
    partes = (nome or "").split()
    if not partes:
        return "Cliente"
    if len(partes) == 1:
        return partes[0]
    return f"{partes[0]} {partes[-1][0].upper()}."


def _formatar_data_iso(data):
    """'2026-12-12T02:06:29' -> '12/12/2026'"""
    try:
        ano, mes, dia = data[:10].split("-")
        return f"{dia}/{mes}/{ano}"
    except (AttributeError, ValueError):
        return data or ""


def _escapar_markdown(texto):
    """Mostra o comentário do cliente como texto puro (sem formatação/links)."""
    import re
    texto = re.sub(r"([\\`*_{}\[\]()#+\-.!|<>~$:])", r"\\\1", texto or "")
    return texto.replace("\n", "  \n")
