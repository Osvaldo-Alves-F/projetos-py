import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime


def consultar_dolar():
    try:
        url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"
        resposta = requests.get(url, timeout=5)
        dados = resposta.json()

        dolar = dados["USDBRL"]

        compra = float(dolar["bid"])
        venda = float(dolar["ask"])
        maxima = float(dolar["high"])
        minima = float(dolar["low"])

        data = datetime.fromtimestamp(int(dolar["timestamp"]))

        lbl_compra.config(text=f"R$ {compra:.2f}")
        lbl_venda.config(text=f"R$ {venda:.2f}")
        lbl_maxima.config(text=f"R$ {maxima:.2f}")
        lbl_minima.config(text=f"R$ {minima:.2f}")
        lbl_data.config(text=data.strftime("%d/%m/%Y %H:%M:%S"))

    except Exception as erro:
        messagebox.showerror("Erro", f"Não foi possível consultar a cotação.\n\n{erro}")


# =======================
# Janela
# =======================

janela = tk.Tk()
janela.title("Cotação do Dólar")
janela.geometry("450x350")
janela.resizable(False, False)

titulo = tk.Label(
    janela,
    text="Cotação do Dólar (USD)",
    font=("Arial", 18, "bold"),
    fg="blue"
)
titulo.pack(pady=15)

frame = ttk.Frame(janela)
frame.pack(pady=10)

ttk.Label(frame, text="Compra:", font=("Arial", 12)).grid(row=0, column=0, sticky="w", padx=10, pady=5)
lbl_compra = ttk.Label(frame, text="--", font=("Arial", 12, "bold"))
lbl_compra.grid(row=0, column=1)

ttk.Label(frame, text="Venda:", font=("Arial", 12)).grid(row=1, column=0, sticky="w", padx=10, pady=5)
lbl_venda = ttk.Label(frame, text="--", font=("Arial", 12, "bold"))
lbl_venda.grid(row=1, column=1)

ttk.Label(frame, text="Máxima:", font=("Arial", 12)).grid(row=2, column=0, sticky="w", padx=10, pady=5)
lbl_maxima = ttk.Label(frame, text="--", font=("Arial", 12, "bold"))
lbl_maxima.grid(row=2, column=1)

ttk.Label(frame, text="Mínima:", font=("Arial", 12)).grid(row=3, column=0, sticky="w", padx=10, pady=5)
lbl_minima = ttk.Label(frame, text="--", font=("Arial", 12, "bold"))
lbl_minima.grid(row=3, column=1)

ttk.Label(frame, text="Atualizado em:", font=("Arial", 12)).grid(row=4, column=0, sticky="w", padx=10, pady=5)
lbl_data = ttk.Label(frame, text="--", font=("Arial", 12))
lbl_data.grid(row=4, column=1)

botao = ttk.Button(
    janela,
    text="Atualizar Cotação",
    command=consultar_dolar
)
botao.pack(pady=20)

consultar_dolar()

janela.mainloop()
