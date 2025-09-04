# questão_4.py
try:
    with open("arquivos_exemplo/jogadores_times.txt", "r", encoding="utf-8") as f:
        linhas = f.readlines()

    dados = []
    with open("arquivos_exemplo/linhas_invalidas.log", "w", encoding="utf-8") as log:
        for linha in linhas:
            partes = linha.strip().split(",")
            if len(partes) == 2:
                nome, time = partes
                dados.append({"nome": nome.strip(), "time": time.strip()})
            else:
                log.write(linha)
    print("Dicionário gerado:", dados)
except FileNotFoundError:
    print("Arquivo jogadores_times.txt não encontrado.")
