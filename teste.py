soma=0
qtdd=0
media=0
maior=0
valor=float(input("digite um valor:"))

if valor %2==0:
    print(f"esse {valor} é par")
else:
    print(F"esse {valor} é impar")

while valor !=999.0:
    soma=soma+valor
    qtdd=qtdd+1

    if qtdd==1:
        maior=valor
    else:
        if valor > maior:
            maior=valor
    valor=float(input("digite um valor:"))

media=soma/qtdd
print(F"\n total da soma {soma}")
print(F"\n media dos valores {media}")
print(F"\n maior numero {maior}")

