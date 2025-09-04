# questão_5.py
import os

conteudo = []

for arquivo in ["arquivos_exemplo/lista_a.txt", "arquivos_exemplo/lista_b.txt"]:
    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            conteudo.extend([linha.strip() for linha in f.readlines()])
    except FileNotFoundError:
        print(f"Arquivo {arquivo} não encontrado. Continuando...")

conteudo_unico = sorted(set(conteudo))

# Garante que o diretório existe
os.makedirs("arquivos_exemplo", exist_ok=True)

with open("arquivos_exemplo/lista_uniq.txt", "w", encoding="utf-8") as f:
    for item in conteudo_unico:
        f.write(item + "\n")

print("Arquivo lista_uniq.txt criado com sucesso!")
