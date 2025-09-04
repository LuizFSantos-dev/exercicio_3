# questao2.py
try:
    with open("arquivos_exemplo/frases.txt", "r", encoding="utf-8") as f:
        linhas = f.readlines()
        nao_vazias = [linha for linha in linhas if linha.strip()]
        print(f"Quantidade de linhas não vazias: {len(nao_vazias)}")
except PermissionError:
    print("Erro: sem permissão para ler o arquivo.")
