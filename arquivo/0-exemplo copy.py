from dataclasses import dataclass
import os
os.system("Cls")

@dataclass
class Clientes:
    nome : str
    idade: int
    altura: float


QUANTIDADE_CLIENTES = 2
lista_clientes = []


#SALVANDO EM UM ARQUIVO
arquivo = "dados_clientes.csv"
with open(arquivo, "r") as arquivo_clientes:
    for linha in arquivo_clientes:
        nome, idade, altura = linha.strip().split(",")
        lista_clientes.append(Clientes(
            nome=nome, idade=int(idade), altura=float(altura)
        ))


print("\n Exibindo dados dos clientes: ")
for cliente in lista_clientes:
    print(f"nome: {cliente.nome}")
    print(f"idade: {cliente.idade}")
    print(f"altura: {cliente.altura}")
    print(f"Cliente salvo com sucesso! \n")