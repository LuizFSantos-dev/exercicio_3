# questao7.py
try:
    with open("arquivos_exemplo/lista_a.txt", "r", encoding="utf-8") as f:
        lista_a = [linha.strip() for linha in f.readlines()]
except FileNotFoundError:
    lista_a = []
    print("Arquivo lista_a.txt não encontrado.")

try:
    with open("arquivos_exemplo/lista_b.txt", "r", encoding="utf-8") as f:
        lista_b = [linha.strip() for linha in f.readlines()]
except FileNotFoundError:
    lista_b = []
    print("Arquivo lista_b.txt não encontrado.")

lista_unica = sorted(set(lista_a + lista_b))

with open("arquivos_exemplo/lista_unica.txt", "w", encoding="utf-8") as f:
    for item in lista_unica:
        f.write(item + "\n")

print("Arquivo lista_unica.txt gerado com sucesso!")
