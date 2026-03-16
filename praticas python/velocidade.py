#pergunta qual velocidade e valor da multa
velocidade=int(input("Qual velocidade do carro:"))
multa=7

#calcula se ta a cima da velocidade ou n ,e se a multa passa de 500
if velocidade >80:
    valor=(velocidade-80)*7
    print(f"Você esta multado, sua multa será de {valor}R$")
    
    if valor >500:
        print("Atençao MULTA GRAVE")

elif velocidade ==80:
    print("Você esta no limite cuidado")

else:
    print("Você esta andando direito pode seguir,boa viagem")   

