def lernotas():
    n=float(input("Digite uma nota para o aluno:"))
    return n


def resultandos (n1,n2):
    media=(n1+n2)/2
    print(f"nota 1 {n1}")
    print(f"nota 2 {n2}")
    print(f"media: {media} resultandos:", end="")
    if media>=7.0:
        print("aprovado")
    else:
        print("reprovado,melhore")
    

a=lernotas()
b=lernotas()
resultandos(a,b)

