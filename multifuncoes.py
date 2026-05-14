import customtkinter as ctk
import requests

# Configuração visual
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Janela Principal
app = ctk.CTk()
app.title("Sistema Multi Funções")
app.geometry("800x600")

# Frame Menu (esquerda) 
frame_menu = ctk.CTkFrame(app, width=200, fg_color="#08536e")  # onde eu renderizo
frame_menu.pack(side= "left", fill="y")  #side define a onde está o objeto

# Frame (Conteúdo)
frame_conteudo = ctk.CTkFrame(app, fg_color="#688891")
frame_conteudo.pack(side="right",fill="both", expand=True)

# Botões
ctk.CTkButton(frame_menu, text="Juros Simples").pack(pady=10, padx=10)

# Loop
app.mainloop()