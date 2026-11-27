from dataclasses import dataclass
import os
os.system("Cls")

@dataclass
class Clientes:
    nome : str
    email: str
    telefone: str
    endereco: str
lista_clientes = []

arquivo = "fornecedor.csv"
with open(arquivo, "a") as arquivo_clientes:
    for linha in arquivo_clientes:
        nome, email, telefone, endereco = linha.strip().split(",")
        lista_clientes.append(Clientes(
            nome=nome, email=email, telefone=telefone, endereco=endereco
        ))