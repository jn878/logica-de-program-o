from dataclasses import dataclass
import os
os.system("cls")

#crie uma classe para os dados de um cliente
#dados: nome, telefone e email

lista_cliente = []


@dataclass
class Cliente:
    nome : str
    idade: int
    telefone : str
    email : str


dados_do_cliente = Cliente(
    nome = input("digite seu nome: "),
    idade = int(input("Digite sua idade: ")),
    telefone = input("digite seu telefone: "),
    email = input("digite seu E-mail: ")
    )

lista_cliente.append(dados_do_cliente)


for cliente in lista_cliente:
    print(f"Nome: {cliente.nome}")
    print(f"Idade: {cliente.idade}") 
    print(f"Telefone: {cliente.telefone}")
    print(f"E-mail: {cliente.email}")
    print("="*15)