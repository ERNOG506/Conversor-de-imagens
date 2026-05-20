from pathlib import Path

from PIL import UnidentifiedImageError

from conversor_imagens.converter import FORMATOS_SUPORTADOS, converter_imagem


def main() -> None:
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            converter_uma_imagem()
        elif opcao == "0":
            print("Programa encerrado. Ate logo!")
            break
        else:
            print("Opcao invalida. Tente novamente.")


def mostrar_menu() -> None:
    print("\n===== Conversor de Imagens =====")
    print("1. Converter imagem")
    print("0. Sair")


def converter_uma_imagem() -> None:
    caminho = input("Caminho da imagem: ").strip().strip('"')
    formato = input("Formato de saida (png, jpg, jpeg, webp, bmp): ").strip()
    pasta_saida = input("Pasta de saida (opcional): ").strip().strip('"')
    qualidade = ler_qualidade()

    try:
        resultado = converter_imagem(
            caminho_entrada=caminho,
            formato_saida=formato,
            pasta_saida=Path(pasta_saida) if pasta_saida else None,
            qualidade=qualidade,
        )
    except FileNotFoundError:
        print("Imagem nao encontrada. Confira o caminho e tente novamente.")
    except UnidentifiedImageError:
        print("O arquivo informado nao parece ser uma imagem valida.")
    except ValueError as erro:
        print(f"Erro: {erro}")
    else:
        print(f"Imagem convertida com sucesso: {resultado}")


def ler_qualidade() -> int:
    valor = input("Qualidade de 1 a 100 (padrao 90): ").strip()

    if not valor:
        return 90

    if not valor.isdigit():
        raise ValueError("Digite um numero valido para qualidade.")

    return int(valor)
