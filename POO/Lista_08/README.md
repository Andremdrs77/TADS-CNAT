# Sistema de Comércio Eletrônico

## Organização

- `modelo/`: entidades. `Usuario` é a classe base de `Cliente` e `Entregador`
  (herança). `Produto` tem imagem e `Venda` tem situação e entregador.
- `persistencia/`: classe `DAO` genérica e DAOs específicos que herdam dela
  (inclui `EntregadorDAO`). `ImagemArquivo` grava as fotos na pasta `imagens/`.
- `servico/`: regras de negócio e operações da aplicação.
- `interface/`: telas Streamlit, uma classe de interface por arquivo.
- `app.py`: ponto de entrada, carrega os dados e inicia a interface.

## Perfis

- Admin: entra com o e-mail `admin` (criado na primeira execução).
  Gerencia clientes, entregadores, categorias, produtos (com foto), reajuste,
  distribuição de entregas e lista as vendas com a situação da entrega.
- Cliente: lista produtos, usa o carrinho, compra, vê suas compras
  (com situação da entrega e imagens) e altera o próprio perfil.
- Entregador: abre conta na aba "Abrir conta", vê suas entregas,
  confirma entregas e altera o próprio perfil.

## Situação do pedido

Pedido realizado -> (admin distribui) -> Pedido enviado ->
(entregador confirma) -> Pedido entregue.

## Como executar

```
pip install streamlit
streamlit run app.py
```

Os arquivos JSON de dados e a pasta `imagens/` ficam na raiz do projeto,
junto de `app.py`. Para começar a apresentação do zero, apague os `.json`
e a pasta `imagens/`.
