compras = []

# 1. Usando um for para pedir os itens (range(3) faz repetir 3 vezes)
for i in range(3):
    item = input(f"Qual o {i+1}º item: ")
    compras.append(item)

print(f"\nSua lista completa: {compras}")

# 2. Usando o for para percorrer a lista e checar cada item
for p in compras:
    if p == "alface":
        print("Cuidado pra não levar a ovelha!")
    elif p == "carne":
        print("Não esqueça de ver o preço do quilo!")
 