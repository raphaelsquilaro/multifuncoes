import customtkinter as ctk

#configurações do visual
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

#janela principal
app = ctk.CTk()
app.title("Sistema Multi Funções")
app.geometry("800x600")

#frame menu (esquerda)
sidebar = ctk.CTkFrame(app, width=200, height=600, fg_color="#FF46A1")
sidebar.pack(side="left", fill="y")


#frame conteúdo (direita)
main = ctk.CTkFrame(app, width=600, height=600, fg_color="#ffffff")
main.pack(side="right", fill="both", expand=True)

#botões
ctk.CTkButton(sidebar, text="Juros Simples").pack(pady=10, padx=10)

#loop
app.mainloop()