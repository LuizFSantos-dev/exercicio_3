# questao1.py
# (Ler ou criar arquivo notas.txt)

try:
    with open("arquivos_exemplo/notas.txt", "r", encoding="utf-8") as f:
        conteudo = f.read()
        print("Conteúdo do arquivo:")
        print(conteudo)
except FileNotFoundError:
    with open("arquivos_exemplo/notas.txt", "w", encoding="utf-8") as f:
        f.write("Arquivo criado.")
    print("Arquivo não existia. Criado com texto: 'Arquivo criado.'")
