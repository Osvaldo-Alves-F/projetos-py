import requests
import sqlite3
from datetime import datetime

DB_PATH = "cotacoes.db"


def criar_banco():
    with sqlite3.connect(DB_PATH) as conexao:
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS cotacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                consulta_em TEXT NOT NULL,
                dolar REAL,
                euro REAL,
                btc REAL
            )
            """
        )


def salvar_cotacao(dolar, euro, btc, consulta_em=None):
    consulta_em = consulta_em or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with sqlite3.connect(DB_PATH) as conexao:
        conexao.execute(
            "INSERT INTO cotacoes (consulta_em, dolar, euro, btc) VALUES (?, ?, ?, ?)",
            (consulta_em, dolar, euro, btc),
        )
    return consulta_em


def obter_cotacoes():
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL"
    try:
        resposta = requests.get(url, timeout=10)
        resposta.raise_for_status()
        return resposta.json()
    except requests.RequestException as error:
        print("Erro na requisição:", error)
    except ValueError:
        print("Resposta não é JSON válido")
    return None


def processar_dados(dados):
    try:
        dolar = float(dados["USDBRL"]["bid"])
        euro = float(dados["EURBRL"]["bid"])
        btc = float(dados["BTCBRL"]["bid"])
        return dolar, euro, btc
    except (KeyError, TypeError, ValueError):
        print("Dados de cotação inválidos")
        return None


def main():
    criar_banco()
    dados = obter_cotacoes()
    if dados is None:
        return

    cotacoes = processar_dados(dados)
    if cotacoes is None:
        return

    dolar, euro, btc = cotacoes
    consulta_em = salvar_cotacao(dolar, euro, btc)

    print(f"Consulta em: {consulta_em}")
    print(f"A cotação do dólar é: R$ {dolar:.2f}")
    print(f"A cotação do euro é: R$ {euro:.2f}")
    print(f"A cotação do bitcoin é: R$ {btc:.2f}")
    print(f"Cotação salva em: {DB_PATH}")


if __name__ == "__main__":
    main()