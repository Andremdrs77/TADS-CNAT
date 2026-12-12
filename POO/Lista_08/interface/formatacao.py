def _formatar_dinheiro(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


def _rotulo_situacao(situacao):
    icones = {
        "Pedido realizado": "🟡",
        "Pedido enviado": "🚚",
        "Pedido entregue": "✅",
    }
    return f"{icones.get(situacao, '')} {situacao}".strip()
