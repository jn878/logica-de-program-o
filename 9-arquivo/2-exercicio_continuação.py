from dataclasses import dataclass
import os
os.system("Cls")

@dataclass
class Clientes:
    nome : str
    email: str
    telefone: str
    endereco: str



QUANTIDADE_CLIENTES = 3
lista_clientes = []


#SALVANDO EM UM ARQUIVO
arquivo = "fornecedor.csv"
with open(arquivo, "r") as arquivo_clientes:
    for linha in arquivo_clientes:
        nome, email, telefone, endereco = linha.strip().split(",")
        lista_clientes.append(Clientes(
            nome=nome, email=email, telefone=telefone, endereco=endereco
        ))


print("\n Exibindo dados dos clientes: ")
for cliente in lista_clientes:
    print(f"nome: {cliente.nome}")
    print(f"email: {cliente.email}")
    print(f"telefone: {cliente.telefone}")
    print(f"endereço: {cliente.endereco}")
    print(f"Cliente salvo com sucesso! \n")