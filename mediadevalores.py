soma=0
qtdd=0
media=0
valor=float(input("digite um valor:"))

while valor > 0.0:
     soma=soma+valor
     qtdd=qtdd+1
     valor=float(input("digite um valor:"))

media = soma / qtdd
print(f"\n total da {soma}")
print(f"\n quantidade de produtos {qtdd}")
print(F"\n media dos valores {media}")   