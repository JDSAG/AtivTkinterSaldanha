import tkinter as tk 

root = tk.Tk() 
root.title("Ativ")
root.geometry("400x300") 

moeda = tk.StringVar(value="dolar")

def converter():
    valor = float(entry_valor.get())

    if moeda.get() == "dolar":
        resultado = valor / 5.0
        resultado_label.config(text=f"US$ {resultado:.2f}")

    elif moeda.get() == "euro":
        resultado = valor / 5.5
        resultado_label.config(text=f"€ {resultado:.2f}")

    elif moeda.get() == "peso":
        resultado = valor * 60
        resultado_label.config(text=f"$ {resultado:.2f}")

# Interface
tk.Label(root, text="Valor em Reais (R$)").pack()
entry_valor = tk.Entry(root)
entry_valor.pack()

tk.Label(root, text="Escolha a moeda").pack()

tk.Radiobutton(root, text="Dólar", variable=moeda, value="dolar").pack()
tk.Radiobutton(root, text="Euro", variable=moeda, value="euro").pack()
tk.Radiobutton(root, text="Peso Argentino", variable=moeda, value="peso").pack()

tk.Button(root, text="Converter", command=converter).pack(pady=10)

resultado_label = tk.Label(root, text="")
resultado_label.pack()

root.mainloop()