from dataclasses import dataclass
import os

os.system("cls")

# Crie uma classe para os dados de um cliente
# Dados: nome, telefone e email
lista_clientes = []

@dataclass
class Cliente:
    nome: str
    telefone: str
    email: str


    def mostrar_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Telefone: {self.telefone}")
        print(f"E-mail: {self.email}")
        print("=" * 30)


    def email_marketing(self):
        print(f"Nome: {self.nome}")
        print(f"E-mail: {self.email}")
        print("=" * 30)

    def whatssap_marketing(self):
        print(f"nome: {self.nome}")
        print(f"telefone: {self.telefone}")
        print("="*30)


for i in range(2):
    dados = Cliente(
        nome=input("Digite seu nome: "),
        telefone=input("Digite seu telefone: "),
        email=input("Digite seu E-mail: ")
    )
    lista_clientes.append(dados)


print("\nExibindo Dados")
for cliente in lista_clientes:
    cliente.mostrar_dados()


print("\nExibindo E-MAIL Marketing")
for cliente in lista_clientes:
    cliente.email_marketing()

print("\n Exibindo Whatssap Marketing")
for cliente in lista_clientes:
    cliente.whatssap_marketing()