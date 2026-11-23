from dataclasses import dataclass
import os
os.system("cls")

@dataclass
class Cliente:
    #nome da variavel: tipo da variavel
    nome : str
    idade : int

lista_clientes = []

#solicitando dados de um cliente
lista_clientes.append(Cliente("marta", 30))
lista_clientes.append(Cliente("Jose", 40))


for cliente in lista_clientes:
    print(f"Nome: {cliente.nome}")
    print(f"Idade: {cliente.idade}")
    print("="*15)