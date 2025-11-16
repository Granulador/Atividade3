import tkinter
import tkinter.messagebox
import customtkinter

customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        # controle do tema (sincroniza com o System/Dark/Light atual)
        self.modo_escuro = (customtkinter.get_appearance_mode() == "Dark")

        # Window
        self.title("Cálculo do IMC - Índice de Massa Corporal")
        self.geometry("650x350")
        self.resizable(False, False)

        # Grid
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar_frame = customtkinter.CTkFrame(self, width=140, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, rowspan=5, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(5, weight=1)

        self.logo_label = customtkinter.CTkLabel(
            self.sidebar_frame,
            text="IMC",
            font=customtkinter.CTkFont(size=20, weight="bold")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        # Campos
        self.label_nome = customtkinter.CTkLabel(self, text="Nome do Paciente:")
        self.label_nome.grid(row=0, column=1, padx=20, pady=(20, 5), sticky="w")
        self.entry_nome = customtkinter.CTkEntry(self, placeholder_text="Digite o nome")
        self.entry_nome.grid(row=0, column=2, padx=20, pady=(20, 5), sticky="ew")

        self.label_idade = customtkinter.CTkLabel(self, text="Idade Completa:")
        self.label_idade.grid(row=1, column=1, padx=20, pady=5, sticky="w")
        self.entry_idade = customtkinter.CTkEntry(self, placeholder_text="Digite a Idade")
        self.entry_idade.grid(row=1, column=2, padx=20, pady=5, sticky="ew")

        self.label_altura = customtkinter.CTkLabel(self, text="Altura (cm):")
        self.label_altura.grid(row=2, column=1, padx=20, pady=5, sticky="w")
        self.entry_altura = customtkinter.CTkEntry(self, placeholder_text="Ex: 170")
        self.entry_altura.grid(row=2, column=1, padx=(150, 20), pady=5, sticky="w")

        self.label_peso = customtkinter.CTkLabel(self, text="Peso (kg):")
        self.label_peso.grid(row=3, column=1, padx=20, pady=5, sticky="w")
        self.entry_peso = customtkinter.CTkEntry(self, placeholder_text="Ex: 70")
        self.entry_peso.grid(row=3, column=1, padx=(150, 20), pady=5, sticky="w")

        # Resultado
        self.resultado_box = customtkinter.CTkTextbox(self, width=300, height=150)
        self.resultado_box.grid(row=2, column=2, rowspan=2, padx=20, pady=10, sticky="nsew")
        self.resultado_box.insert("0.0", "Resultado")

        # Botões
        self.btn_calcular = customtkinter.CTkButton(self, text="Calcular", command=self.calcular_imc)
        self.btn_calcular.grid(row=4, column=1, padx=10, pady=10, sticky="e")

        self.btn_reiniciar = customtkinter.CTkButton(self, text="Reiniciar", command=self.reiniciar)
        self.btn_reiniciar.grid(row=4, column=2, padx=10, pady=10, sticky="w")

        self.btn_sair = customtkinter.CTkButton(self, text="Sair", command=self.quit)
        self.btn_sair.grid(row=4, column=2, padx=10, pady=10, sticky="e")

        # Botão de tema (emoji baseado no tema atual)
        tema_emoji = "🌚" if self.modo_escuro else "🌞"
        self.btn_tema = customtkinter.CTkButton(
            self.sidebar_frame,
            text=tema_emoji,
            width=40,
            command=self.alternar_tema,
            font=("Segoe UI Emoji", 28) 
        )
        self.btn_tema.grid(row=4, column=0, pady=10)

    # --- Funções ---
    def calcular_imc(self):
        try:
            altura = float(self.entry_altura.get()) / 100
            peso = float(self.entry_peso.get())
            imc = peso / (altura * altura)

            if imc < 18.5:
                estado = "Abaixo do peso"
            elif imc < 25:
                estado = "Peso normal"
            elif imc < 30:
                estado = "Sobrepeso"
            elif imc < 35:
                estado = "Obesidade grau I"
            elif imc < 40:
                estado = "Obesidade grau II"
            else:
                estado = "Obesidade grau III"

            texto = (
                f"Paciente: {self.entry_nome.get()}\n"
                f"Idade: {self.entry_idade.get()} anos\n\n"
                f"IMC calculado: {imc:.2f}\n"
                f"Classificação: {estado}"
            )

            self.resultado_box.delete("0.0", "end")
            self.resultado_box.insert("0.0", texto)

        except Exception:
            tkinter.messagebox.showerror("Erro", "Digite valores válidos!")

    def reiniciar(self):
        self.entry_nome.delete(0, "end")
        self.entry_idade.delete(0, "end")
        self.entry_altura.delete(0, "end")
        self.entry_peso.delete(0, "end")
        self.resultado_box.delete("0.0", "end")
        self.resultado_box.insert("0.0", "Resultado")

    def alternar_tema(self):
        if self.modo_escuro:
            customtkinter.set_appearance_mode("Light")
            self.modo_escuro = False
            self.btn_tema.configure(text="🌞")
        else:
            customtkinter.set_appearance_mode("Dark")
            self.modo_escuro = True
            self.btn_tema.configure(text="🌚")


if __name__ == "__main__":
    app = App()
    app.mainloop()
