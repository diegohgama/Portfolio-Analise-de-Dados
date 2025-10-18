import csv
import random
import uuid

# --- Configurações ---
# Nome do arquivo que será criado
filename = "base_dados_distribuida.csv"
# Número de linhas de dados a serem geradas
num_rows = 800000

# Cabeçalho das colunas
headers = ['ID', 'Idade', 'Estado']

# Lista de estados para seleção aleatória
states = ['SP', 'RJ', 'MG', 'PR', 'BA', 'RS', 'SC', 'PE', 'GO', 'AM', 'CE', 'DF']

# --- Início da Geração ---
print(f"Iniciando a geração de {num_rows} linhas para o arquivo '{filename}'...")
print("Isso pode levar alguns instantes.")

try:
    # Abre (ou cria) o arquivo no modo de escrita ('w')
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        
        # 1. Escreve o cabeçalho
        writer.writerow(headers)

        # 2. Gera e escreve cada uma das 800.000 linhas
        for i in range(num_rows):
            row = [
                str(uuid.uuid4()),          # Gera um ID único
                random.randint(18, 85),     # Gera uma idade entre 18 e 85
                random.choice(states)       # Escolhe um estado da lista
            ]
            writer.writerow(row)
            
            # Opcional: Imprime o progresso para saber que está funcionando
            if (i + 1) % 100000 == 0:
                print(f"... {i + 1} linhas geradas.")

    print(f"\nArquivo '{filename}' foi criado com sucesso!")

except Exception as e:
    print(f"Ocorreu um erro ao tentar criar o arquivo: {e}")