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

for i in range(QUANTIDADE_CLIENTES):
    novo_cliente = Clientes(
        nome= input("digite seu nome "),
        email= input("digite seu email "),
        telefone= input("digite seu telefone  "),
        endereco= input("digite seu endereço ")
    )
    lista_clientes.append(novo_cliente)

#SALVANDO EM UM ARQUIVO
    arquivo = "dados_clientes.csv"
    with open(arquivo, "a") as arquivo_clientes:
        for cliente in lista_clientes:
            arquivo_clientes.write(f"{cliente.nome}, {cliente.email}, {cliente.telefone}, {cliente.endereco} \n")

            print(f"Cliente salvo com sucesso! \n")