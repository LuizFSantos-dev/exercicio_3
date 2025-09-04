# questao3.py
try:
    with open("arquivos_exemplo/comentarios.txt", "r", encoding="utf-8") as f:
        texto = f.read()

    texto = " ".join(texto.split())      # remove espaços extras
    texto = texto.replace("...", ".")    # troca reticências por ponto

    with open("arquivos_exemplo/comentarios_limpos.txt", "w", encoding="utf-8") as f:
        f.write(texto)

    print("Arquivo comentarios_limpos.txt gerado com sucesso!")
except UnicodeDecodeError:
    print("Erro de codificação no arquivo (UTF-8 ou Latin-1).")
