from dataclasses import dataclass
import os

os.system("cls")

@dataclass
class Fornecedor:
    nome: str
    email: str
    telefone: str
    endereco: str


QUANTIDADE_FORNECEDORES = 2
lista_fornecedores = []

# Cadastrando os fornecedores
for i in range(QUANTIDADE_FORNECEDORES):
    novo_fornecedor = Fornecedor(
        nome=input('Digite o nome do fornecedor: '),
        email=input('Digite o e-mail: '),
        telefone=input('Digite o telefone: '),
        endereco=input('Digite o endereço: ')
    )

    lista_fornecedores.append(novo_fornecedor)


# Salvando em um arquivo
arquivo = 'fornecedor.csv'

with open(arquivo, 'a', encoding='utf-8') as arquivo_fornecedores:
    for fornecedor in lista_fornecedores:
        arquivo_fornecedores.write(
            f'{fornecedor.nome}, {fornecedor.email}, '
            f'{fornecedor.telefone}, {fornecedor.endereco}\n'
        )

print('Fornecedores salvos com sucesso!\n')
