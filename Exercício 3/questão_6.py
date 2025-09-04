# questao6.py
import string

try:
    with open("arquivos_exemplo/texto.txt", "r", encoding="utf-8") as f:
        texto = f.read().lower()

    for p in string.punctuation:
        texto = texto.replace(p, " ")

    palavras = texto.split()
    unicas = set(palavras)

    print(f"Quantidade de palavras distintas: {len(unicas)}")
except FileNotFoundError:
    print("Arquivo texto.txt não encontrado.")
