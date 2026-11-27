
import csv

# Abrir o arquivo CSV
with open("fornecedor.csv", "r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")
    fornecedores = list(leitor)

# Verificar se existem fornecedores cadastrados
if fornecedores:
    print("\n========== LISTA DE FORNECEDORES ==========\n")

    # Obter os nomes das colunas
    colunas = fornecedores[0].keys()

    # Exibir os fornecedores
    for i, fornecedor in enumerate(fornecedores, start=1):
        print(f"FORNECEDOR {i}")
        print("-" * 40)

        for coluna in colunas:
            print(f"{coluna}: {fornecedor[coluna]}")

        print("-" * 40)
else:
    print("Nenhum fornecedor encontrado.")
