 from dataclasses import dataclass
import os

os.system("cls")

@dataclass
class clientes:
    nome: str
    idade: int
    altura: float


Quantidades_clientes = 2
lista_clientes = []

# Cadastrando os clientes
for i in range(Quantidades_clientes):
    novo_cliente = clientes(
        nome=input('Digite seu nome: '),
        idade=int(input('Digite sua idade: ')),
        altura=float(input('Digite sua altura: '))
    )

    lista_clientes.append(novo_cliente)


# Salvando em um arquivo
arquivo = 'dados_clientes.csv'

with open(arquivo, 'a') as arquivo_clientes:
    for cliente in lista_clientes:
        arquivo_clientes.write(
            f'{cliente.nome}, {cliente.idade}, {cliente.altura}\n'
        )

print('Clientes salvos com sucesso!\n')

