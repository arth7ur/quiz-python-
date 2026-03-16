n1=float(input("Digite a priemira nota:"))
n2=float(input("Digite a segunda nota:"))
mediafinal=(n1+n2)/2

if mediafinal >=7.0:
    print(f"media final é {mediafinal} aprovado")
elif mediafinal>=6.0:
    print(F"media final é {mediafinal} quase passou")
else:
    print(f"media final é {mediafinal} reprovado")