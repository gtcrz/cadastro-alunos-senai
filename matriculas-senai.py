import tkinter as tk
from tkinter import messagebox


def adicionar():
    nome = entrada_nome.get().strip()
    curso = entrada_curso.get().strip()

    if not nome or not curso:
        messagebox.showwarning("Campos vazios", "Por favor, preencha os dois campos.")
        return

    lista.insert(tk.END, f"{nome} - {curso}")
    entrada_nome.delete(0, tk.END)
    entrada_curso.delete(0, tk.END)
    entrada_nome.focus()


def limpar_lista():
    lista.delete(0, tk.END)


janela = tk.Tk()
janela.title("Cadastro de Alunos - SENAI")
janela.geometry("400x400")

tk.Label(janela, text="Nome do aluno").pack(pady=(10, 0))
entrada_nome = tk.Entry(janela, width=40)
entrada_nome.pack(pady=(0, 5))

tk.Label(janela, text="Curso").pack(pady=(5, 0))
entrada_curso = tk.Entry(janela, width=40)
entrada_curso.pack(pady=(0, 10))

frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=5)

tk.Button(frame_botoes, text="Adicionar", width=15, command=adicionar).pack(side=tk.LEFT, padx=5)
tk.Button(frame_botoes, text="Limpar lista", width=15, command=limpar_lista).pack(side=tk.LEFT, padx=5)

frame_lista = tk.Frame(janela)
frame_lista.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

scrollbar = tk.Scrollbar(frame_lista)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

lista = tk.Listbox(frame_lista, yscrollcommand=scrollbar.set)
lista.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.config(command=lista.yview)

janela.mainloop()