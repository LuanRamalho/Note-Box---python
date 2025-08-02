import tkinter as tk

# Função para criar a "note box"
def criar_note_box(master):
    # Frame principal
    box = tk.Frame(master, bg="white", bd=0, highlightthickness=0)
    box.place(relx=0.5, rely=0.5, anchor="center", width=300, height=150)

    # Faixa colorida à esquerda (como a border-left)
    faixa = tk.Frame(box, bg="#4f46e5", width=6)
    faixa.pack(side="left", fill="y")

    # Conteúdo da nota
    conteudo = tk.Frame(box, bg="white", padx=15, pady=15)
    conteudo.pack(side="right", fill="both", expand=True)

    titulo = tk.Label(conteudo, text="📌 Note", bg="white", fg="#1e293b",
                      font=("Segoe UI", 12, "bold"))
    titulo.pack(anchor="w")

    mensagem = tk.Label(
        conteudo,
        text="This is an appealing note box. Use it to display tips, alerts, or key points anywhere on your site.",
        bg="white", fg="#475569", wraplength=240, justify="left",
        font=("Segoe UI", 10)
    )
    mensagem.pack(anchor="w", pady=(5, 0))


# Janela principal
root = tk.Tk()
root.title("Note Box")
root.geometry("400x250")
root.configure(bg="#f0f4f8")

criar_note_box(root)

root.mainloop()
