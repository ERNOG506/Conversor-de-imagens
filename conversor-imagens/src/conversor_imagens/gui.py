from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from PIL import UnidentifiedImageError

from conversor_imagens.converter import FORMATOS_SUPORTADOS, converter_imagem

try:
    from tkinterdnd2 import DND_FILES, TkinterDnD
except ImportError:
    DND_FILES = None
    TkinterDnD = None


class ConversorImagensApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Conversor de Imagens")
        self.root.geometry("680x460")
        self.root.minsize(620, 420)
        self.root.configure(bg="#f4f6f8")

        self.caminho_imagem: Path | None = None
        self.formato_var = tk.StringVar(value="png")
        self.qualidade_var = tk.IntVar(value=90)
        self.pasta_saida_var = tk.StringVar(value="")
        self.status_var = tk.StringVar(value="Clique na area ou arraste uma imagem para comecar.")

        self._criar_interface()
        self._configurar_arrastar_soltar()

    def _criar_interface(self) -> None:
        container = ttk.Frame(self.root, padding=24)
        container.pack(fill="both", expand=True)

        titulo = ttk.Label(
            container,
            text="Conversor de Imagens",
            font=("Segoe UI", 22, "bold"),
        )
        titulo.pack(anchor="w")

        subtitulo = ttk.Label(
            container,
            text="Converta imagens para PNG, JPG, WEBP ou BMP.",
            font=("Segoe UI", 11),
        )
        subtitulo.pack(anchor="w", pady=(4, 18))

        self.drop_area = tk.Frame(
            container,
            bg="#ffffff",
            highlightbackground="#9aa4b2",
            highlightthickness=2,
            height=150,
            cursor="hand2",
        )
        self.drop_area.pack(fill="x")
        self.drop_area.pack_propagate(False)
        self.drop_area.bind("<Button-1>", lambda _event: self.escolher_imagem())

        self.drop_label = tk.Label(
            self.drop_area,
            text="Arraste uma imagem aqui\nou clique para escolher um arquivo",
            bg="#ffffff",
            fg="#334155",
            font=("Segoe UI", 14, "bold"),
            cursor="hand2",
        )
        self.drop_label.pack(expand=True)
        self.drop_label.bind("<Button-1>", lambda _event: self.escolher_imagem())

        opcoes = ttk.Frame(container)
        opcoes.pack(fill="x", pady=20)

        ttk.Label(opcoes, text="Formato de saida").grid(row=0, column=0, sticky="w")
        formato_combo = ttk.Combobox(
            opcoes,
            textvariable=self.formato_var,
            values=list(FORMATOS_SUPORTADOS.keys()),
            state="readonly",
            width=12,
        )
        formato_combo.grid(row=1, column=0, sticky="w", pady=(4, 0))

        ttk.Label(opcoes, text="Qualidade").grid(row=0, column=1, sticky="w", padx=(24, 0))
        qualidade = ttk.Spinbox(
            opcoes,
            from_=1,
            to=100,
            textvariable=self.qualidade_var,
            width=8,
        )
        qualidade.grid(row=1, column=1, sticky="w", padx=(24, 0), pady=(4, 0))

        ttk.Label(opcoes, text="Pasta de saida").grid(row=0, column=2, sticky="w", padx=(24, 0))
        pasta_frame = ttk.Frame(opcoes)
        pasta_frame.grid(row=1, column=2, sticky="ew", padx=(24, 0), pady=(4, 0))
        opcoes.columnconfigure(2, weight=1)

        pasta_entry = ttk.Entry(pasta_frame, textvariable=self.pasta_saida_var)
        pasta_entry.pack(side="left", fill="x", expand=True)

        ttk.Button(
            pasta_frame,
            text="Escolher",
            command=self.escolher_pasta_saida,
        ).pack(side="left", padx=(8, 0))

        acoes = ttk.Frame(container)
        acoes.pack(fill="x", pady=(4, 16))

        ttk.Button(
            acoes,
            text="Escolher imagem",
            command=self.escolher_imagem,
        ).pack(side="left")

        ttk.Button(
            acoes,
            text="Converter",
            command=self.converter,
        ).pack(side="left", padx=(12, 0))

        status = ttk.Label(
            container,
            textvariable=self.status_var,
            wraplength=600,
            font=("Segoe UI", 10),
        )
        status.pack(anchor="w", pady=(8, 0))

        dica = ttk.Label(
            container,
            text="Dica: se arrastar e soltar nao funcionar, instale as dependencias com py -m pip install -r requirements.txt.",
            wraplength=600,
            font=("Segoe UI", 9),
            foreground="#64748b",
        )
        dica.pack(anchor="w", pady=(10, 0))

    def _configurar_arrastar_soltar(self) -> None:
        if DND_FILES is None:
            return

        self.drop_area.drop_target_register(DND_FILES)
        self.drop_area.dnd_bind("<<Drop>>", self._arquivo_arrastado)
        self.drop_label.drop_target_register(DND_FILES)
        self.drop_label.dnd_bind("<<Drop>>", self._arquivo_arrastado)

    def escolher_imagem(self) -> None:
        caminho = filedialog.askopenfilename(
            title="Escolha uma imagem",
            filetypes=[
                ("Imagens", "*.png *.jpg *.jpeg *.webp *.bmp"),
                ("Todos os arquivos", "*.*"),
            ],
        )

        if caminho:
            self.definir_imagem(Path(caminho))

    def escolher_pasta_saida(self) -> None:
        pasta = filedialog.askdirectory(title="Escolha a pasta de saida")

        if pasta:
            self.pasta_saida_var.set(pasta)

    def definir_imagem(self, caminho: Path) -> None:
        self.caminho_imagem = caminho
        self.drop_label.configure(text=f"Imagem selecionada:\n{caminho.name}")
        self.status_var.set(f"Pronto para converter: {caminho}")

    def converter(self) -> None:
        if self.caminho_imagem is None:
            messagebox.showwarning("Nenhuma imagem", "Escolha ou arraste uma imagem primeiro.")
            return

        try:
            destino = converter_imagem(
                caminho_entrada=self.caminho_imagem,
                formato_saida=self.formato_var.get(),
                pasta_saida=self.pasta_saida_var.get() or None,
                qualidade=int(self.qualidade_var.get()),
            )
        except FileNotFoundError:
            messagebox.showerror("Erro", "Imagem nao encontrada.")
        except UnidentifiedImageError:
            messagebox.showerror("Erro", "O arquivo informado nao parece ser uma imagem valida.")
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro))
        else:
            self.status_var.set(f"Imagem convertida com sucesso: {destino}")
            messagebox.showinfo("Conversao concluida", f"Imagem salva em:\n{destino}")

    def _arquivo_arrastado(self, event) -> None:
        caminhos = self.root.tk.splitlist(event.data)

        if not caminhos:
            return

        self.definir_imagem(Path(caminhos[0]))


def main() -> None:
    if TkinterDnD is not None:
        root = TkinterDnD.Tk()
    else:
        root = tk.Tk()

    app = ConversorImagensApp(root)
    root.mainloop()
