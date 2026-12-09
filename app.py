"""Calculadora com interface moderna (CustomTkinter)."""

import customtkinter as ctk

from calculadora.core import ErroCalculo, calcular, formatar

ctk.set_appearance_mode("dark")

FUNDO = "#0f172a"
PAINEL = "#1e293b"
NUMERO = "#334155"
OPERADOR = "#6366f1"
IGUAL = "#22c55e"
LIMPAR = "#ef4444"

BOTOES = [
    ["C", "(", ")", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "−"],
    ["1", "2", "3", "+"],
    ["⌫", "0", ",", "="],
]


class Calculadora(ctk.CTk):
    def __init__(self):
        super().__init__(fg_color=FUNDO)
        self.title("Calculadora")
        self.geometry("380x600")
        self.resizable(False, False)
        self.historico = []
        self._montar_tela()
        self._atalhos_teclado()

    # ---------- interface ----------
    def _montar_tela(self):
        visor = ctk.CTkFrame(self, fg_color=PAINEL, corner_radius=18)
        visor.pack(fill="x", padx=18, pady=(18, 10))

        self.lbl_historico = ctk.CTkLabel(
            visor, text="", anchor="e", text_color="#94a3b8", font=("Segoe UI", 14)
        )
        self.lbl_historico.pack(fill="x", padx=18, pady=(14, 0))

        self.lbl_expressao = ctk.CTkLabel(
            visor, text="", anchor="e", text_color="#cbd5e1", font=("Segoe UI", 18)
        )
        self.lbl_expressao.pack(fill="x", padx=18)

        self.lbl_resultado = ctk.CTkLabel(
            visor, text="0", anchor="e", text_color="white", font=("Segoe UI", 44, "bold")
        )
        self.lbl_resultado.pack(fill="x", padx=18, pady=(0, 14))

        teclado = ctk.CTkFrame(self, fg_color="transparent")
        teclado.pack(fill="both", expand=True, padx=14, pady=(0, 14))

        for i, linha in enumerate(BOTOES):
            teclado.rowconfigure(i, weight=1)
            for j, texto in enumerate(linha):
                teclado.columnconfigure(j, weight=1)
                cor = NUMERO
                if texto in "÷×−+()":
                    cor = OPERADOR
                elif texto == "=":
                    cor = IGUAL
                elif texto == "C":
                    cor = LIMPAR
                ctk.CTkButton(
                    teclado, text=texto, fg_color=cor, hover_color=self._clarear(cor),
                    corner_radius=16, font=("Segoe UI", 24, "bold"),
                    command=lambda t=texto: self.clicar(t),
                ).grid(row=i, column=j, sticky="nsew", padx=5, pady=5)

    @staticmethod
    def _clarear(cor_hex):
        r, g, b = (int(cor_hex[i:i + 2], 16) for i in (1, 3, 5))
        return "#%02x%02x%02x" % tuple(min(255, c + 30) for c in (r, g, b))

    def _atalhos_teclado(self):
        mapa = {"*": "×", "/": "÷", "-": "−", ".": ",", "Return": "=",
                "KP_Enter": "=", "BackSpace": "⌫", "Escape": "C", "Delete": "C"}

        def tecla(evento):
            chave = evento.keysym if evento.keysym in mapa else evento.char
            chave = mapa.get(chave, chave)
            if chave and (chave.isdigit() or chave in "+−×÷(),=⌫C"):
                self.clicar(chave)

        self.bind("<Key>", tecla)

    # ---------- lógica ----------
    def clicar(self, tecla: str):
        atual = self.lbl_expressao.cget("text")
        if tecla == "C":
            self.lbl_expressao.configure(text="")
            self.lbl_resultado.configure(text="0", text_color="white")
        elif tecla == "⌫":
            self.lbl_expressao.configure(text=atual[:-1])
        elif tecla == "=":
            self._resolver(atual)
        else:
            self.lbl_expressao.configure(text=atual + tecla)
            self._previa(atual + tecla)

    def _previa(self, expressao):
        try:
            self.lbl_resultado.configure(text=formatar(calcular(expressao)), text_color="#94a3b8")
        except ErroCalculo:
            pass

    def _resolver(self, expressao):
        try:
            resultado = formatar(calcular(expressao))
        except ErroCalculo as erro:
            self.lbl_resultado.configure(text=str(erro), text_color="#f87171",
                                         font=("Segoe UI", 20, "bold"))
            return
        self.historico.append(f"{expressao} = {resultado}")
        self.lbl_historico.configure(text=self.historico[-1])
        self.lbl_expressao.configure(text=resultado)
        self.lbl_resultado.configure(text=resultado, text_color="white",
                                     font=("Segoe UI", 44, "bold"))


if __name__ == "__main__":
    Calculadora().mainloop()
