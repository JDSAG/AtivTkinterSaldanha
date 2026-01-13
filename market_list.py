import tkinter as tk 

root = tk.Tk() 
root.title("Ativ")
root.geometry("400x300") 

itens = {
    "Arroz": tk.IntVar(),
    "Feijão": tk.IntVar(),
    "Leite": tk.IntVar(),
    "Carne": tk.IntVar()
}

def gerar_lista():
    lista = {}

    for item, var in itens.items():
        if var.get() == 1:
            lista[item] = True
        
    if lista:
        label_resultado.config(
        text="Item(s) adicionado(s) com sucesso!"
        )
    else:
        label_resultado.config(
        text="Nenhum item selecionado."
        )



tk.Label(root, text="Selecione os itens").pack()

for item, var in itens.items():
    tk.Checkbutton(root, text=item, variable=var).pack(anchor="w")

tk.Button(root, text="Adicionar à lista", command=gerar_lista).pack(pady=10)

label_resultado = tk.Label(root, text="")
label_resultado.pack()

root.mainloop()