nomr=input("Qual o nome do dispositivo?")
ip=input("Qual o enderenço IP?")

if ip.startswith ("192"):
    print(f"O dispositivo {nomr} está validade com sucesso")
else:
    print(f"O dispositivo {nomr} está invalido,tente de novo")