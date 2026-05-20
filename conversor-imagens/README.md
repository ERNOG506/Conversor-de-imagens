# Conversor de Imagens

Projeto em Python com interface grafica para converter imagens entre diferentes
formatos, como PNG, JPG, JPEG, WEBP e BMP.

O programa abre uma janela onde o usuario pode clicar para escolher uma imagem
no gerenciador de arquivos ou arrastar uma imagem diretamente para a tela.

## Funcionalidades

- Interface grafica com Tkinter
- Escolha de imagem pelo gerenciador de arquivos
- Suporte a arrastar e soltar imagens
- Conversao para PNG
- Conversao para JPG/JPEG
- Conversao para WEBP
- Conversao para BMP
- Escolha da pasta de saida
- Controle de qualidade da imagem final
- Tratamento de imagens com transparencia ao converter para JPG
- Validacao de formato e caminho de arquivo
- Testes automatizados

## Tecnologias

- Python 3.10+
- Pillow
- Tkinter
- tkinterdnd2
- pathlib
- unittest

## Estrutura do projeto

```txt
conversor-imagens/
├── main.py
├── README.md
├── .gitignore
├── requirements.txt
├── LICENSE
├── exemplos/
│   └── .gitkeep
├── src/
│   └── conversor_imagens/
│       ├── __init__.py
│       ├── cli.py
│       ├── converter.py
│       └── gui.py
└── tests/
    ├── __init__.py
    └── test_converter.py
```

## Como instalar

Entre na pasta do projeto:

```powershell
cd "C:\Users\nogue\Documents\Codex\projetos\conversor-imagens"
```

Instale as dependencias:

```powershell
py -m pip install -r requirements.txt
```

## Como executar

```powershell
py main.py
```

## Como usar

1. Abra o programa.
2. Clique na area central para escolher uma imagem ou arraste uma imagem para la.
3. Escolha o formato de saida.
4. Escolha a qualidade.
5. Escolha uma pasta de saida, se quiser.
6. Clique em `Converter`.

## Observacao sobre arrastar e soltar

O clique para escolher arquivo funciona apenas com Tkinter, que ja acompanha o
Python. Para arrastar e soltar imagens na janela, instale as dependencias do
projeto com:

```powershell
py -m pip install -r requirements.txt
```

## Como rodar os testes

```powershell
py -m unittest discover -s tests
```

## Objetivo do projeto

Este projeto demonstra:

- criacao de interface grafica;
- manipulacao de arquivos;
- processamento de imagens;
- uso de bibliotecas externas;
- validacao de entradas;
- organizacao de projeto Python;
- separacao entre interface e regra de negocio;
- testes automatizados.
