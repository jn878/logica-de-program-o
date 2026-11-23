from dataclasses import dataclass
import os
os.system("cls")

#crie uma classe para um paciente
#dados: nome. idade, telefone, endereço.

#crie a funçao para mostrar:
# - todos os dados
# - somente nome e idade
# - somente nome e telefone

lista_clientes = []

@dataclass
class Cliente:
    nome : str
    idade: int
    telefone : str
    endereco : str


    def mostrar_dados(self):
        print(f"\nNome: {self.nome}")
        print(f"Idade: {self.idade}")
        print(f"Telefone: {self.telefone}")
        print(f"Endereço: {self.endereco}")
        print("=" * 30)

    def nome_idade(self):
        print(f"\nNome: {self.nome}")
        print(f"Idade: {self.idade}")
        print("=" * 30)

    def nome_telefone(self):
        print(f"\nNome: {self.nome}")
        print(f"telefone: {self.telefone}")


dados = Cliente(
    nome =   input("Digite seu nome: "),
    idade =  int(input("Digite sua idade  ")),
    telefone =   input("Digite seu telefone: "),
    endereco =   input("Digite seu Endereço: ")
    )
lista_clientes.append(dados)


print("\nExibindo Dados Completos ")
for cliente in lista_clientes:
    cliente.mostrar_dados()

print(f"\n Exibindo Nome e Idade")
for cliente in lista_clientes:
    cliente.nome_idade()

print(f"\nExibindo Nome e Telefone")
for cliente in lista_clientes:
    cliente.nome_telefone()