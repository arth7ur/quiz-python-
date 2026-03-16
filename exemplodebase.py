binario = input('Digite um número binário: ')  # Ex: 1011
decimal = 0
# len(binario) é 4, então a posição começa em 3 (3, 2, 1, 0)
posicao = len(binario) - 1 

for bit in binario:
    if bit == '1':
        # Aqui usamos a POTÊNCIA (**) e a SOMA COMPOSTA (+=)
        decimal += 2 ** posicao 
    
    # Aqui usamos a SUBTRAÇÃO COMPOSTA (-=) para descer a posição
    posicao -= 1

print(f'O binário {binario} em decimal é {decimal}')