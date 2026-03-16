def total():
    preço=float(input("Qual o preço do produto?"))
    unidade=float(input("quero:"))
    return preço,unidade


def resultando (n1,n2):
    valor=(n1*n2)
    print(f"preço r$ {n1:.2f}")
    print(f"quantidade {n2}")
    print(f"valor: {valor}  resultando: {valor:.2f}")

p,u=total()   
resultando(p,u)



