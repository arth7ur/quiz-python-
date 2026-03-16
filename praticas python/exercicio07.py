valor=float(input("Qual valor da casa:"))
salario=float(input("Quanto vc recebe de salario:"))
anos=int(input("Quantos anos vai pagar:"))
meses=anos*12
prestaçao=valor/meses

if prestaçao<=salario*0.30:
    print(f"o valor da prestaçao é {prestaçao:.2f} , aprovado")

else:
    print(F" o valor da prestaçao é {prestaçao:.2f} , esta negado")