def anota_estudo(texto):
    with open('diario_ia.txt','a') as arquivo:
        arquivo.write(f'Estudei hoje {texto}')
        print(f'resgritos {texto} salvo')


def ver_diario():
    print('\n-----diario de IA----')
    try:
        with open('diario_ia.txt','r') as arquivo:
          for linha in arquivo:
              print(f'{linha.strip()}')
    except FileNotFoundError:
       print('o diario ainda ta vazio')

# --- ADICIONE ISTO AO FINAL DO ARQUIVO ---

# 1. Chama a função para gravar algo
anota_estudo('Mitigação de Vieses') 

# 2. Chama a função para ler e mostrar o que foi gravado
ver_diario()
              