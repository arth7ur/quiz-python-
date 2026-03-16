def estoque():
    nome=input("Qual o nome do jogo?")
    qdtt=float(input("quantas unidades tem no estoque?"))
    return nome,qdtt


def resultando():
    nome, qdtt = estoque()
    if qdtt>0:
        print(f"O jogo {nome} está disponivel")
    else:
        print(f"O jogo {nome} está em falta ,volte despois")

resultando()
