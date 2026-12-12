from pathlib import Path


class ImagemArquivo:
    """Guarda as imagens dos produtos como arquivos na pasta imagens/."""

    pasta = Path(__file__).resolve().parents[1] / "imagens"
    extensoes = (".png", ".jpg", ".jpeg", ".webp", ".gif")

    @classmethod
    def salvar(cls, id_produto, nome_original, conteudo):
        extensao = Path(nome_original or "").suffix.lower()
        if extensao not in cls.extensoes:
            raise ValueError("Formato de imagem não suportado. "
                             "Use PNG, JPG, JPEG, WEBP ou GIF.")
        if not conteudo:
            raise ValueError("O arquivo de imagem está vazio.")
        cls.pasta.mkdir(exist_ok=True)
        # Remove imagem anterior do produto caso a extensão mude.
        for ext in cls.extensoes:
            antiga = cls.pasta / f"produto_{id_produto}{ext}"
            if ext != extensao and antiga.exists():
                antiga.unlink()
        nome = f"produto_{id_produto}{extensao}"
        (cls.pasta / nome).write_bytes(conteudo)
        return nome

    @classmethod
    def caminho(cls, nome):
        if not nome:
            return None
        arquivo = cls.pasta / Path(nome).name
        return str(arquivo) if arquivo.exists() else None

    @classmethod
    def excluir(cls, nome):
        if not nome:
            return
        arquivo = cls.pasta / Path(nome).name
        if arquivo.exists():
            arquivo.unlink()
