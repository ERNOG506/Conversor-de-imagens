from pathlib import Path

from PIL import Image


FORMATOS_SUPORTADOS = {
    "png": "PNG",
    "jpg": "JPEG",
    "jpeg": "JPEG",
    "webp": "WEBP",
    "bmp": "BMP",
}


def converter_imagem(
    caminho_entrada: str | Path,
    formato_saida: str,
    pasta_saida: str | Path | None = None,
    qualidade: int = 90,
) -> Path:
    entrada = Path(caminho_entrada)
    formato = normalizar_formato(formato_saida)

    if not entrada.exists():
        raise FileNotFoundError("Imagem de entrada nao encontrada.")

    if not entrada.is_file():
        raise ValueError("O caminho informado nao e um arquivo.")

    if qualidade < 1 or qualidade > 100:
        raise ValueError("A qualidade deve estar entre 1 e 100.")

    destino = criar_caminho_saida(entrada, formato_saida, pasta_saida)

    with Image.open(entrada) as imagem:
        imagem_convertida = preparar_imagem_para_formato(imagem, formato)
        parametros = {}

        if formato in {"JPEG", "WEBP"}:
            parametros["quality"] = qualidade

        imagem_convertida.save(destino, formato, **parametros)

    return destino


def normalizar_formato(formato_saida: str) -> str:
    formato = formato_saida.strip().lower().replace(".", "")

    if formato not in FORMATOS_SUPORTADOS:
        formatos = ", ".join(FORMATOS_SUPORTADOS.keys())
        raise ValueError(f"Formato nao suportado. Use: {formatos}.")

    return FORMATOS_SUPORTADOS[formato]


def criar_caminho_saida(
    entrada: Path,
    formato_saida: str,
    pasta_saida: str | Path | None,
) -> Path:
    extensao = formato_saida.strip().lower().replace(".", "")
    pasta = Path(pasta_saida) if pasta_saida else entrada.parent
    pasta.mkdir(parents=True, exist_ok=True)

    nome_arquivo = entrada.stem + "." + extensao
    return pasta / nome_arquivo


def preparar_imagem_para_formato(imagem: Image.Image, formato: str) -> Image.Image:
    if formato == "JPEG" and imagem.mode in {"RGBA", "LA", "P"}:
        fundo = Image.new("RGB", imagem.size, (255, 255, 255))

        if imagem.mode == "P":
            imagem = imagem.convert("RGBA")

        fundo.paste(imagem, mask=imagem.getchannel("A"))
        return fundo

    if formato in {"JPEG", "BMP"} and imagem.mode != "RGB":
        return imagem.convert("RGB")

    return imagem.copy()
