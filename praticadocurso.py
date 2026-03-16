#funçao pra grava arquivos
def regristra_cursos(nome):
    with open('meus_cursos.txt','a') as arquivos:
        arquivos.write(f'{nome}\n')
        print(f"cursos {nome} registrando com sucesso")


def listas_cursos():
    print("\n----cursos concluidos----")
    try:
        with open('meus_cursos.txt','r') as arquivos:
            for linhas in arquivos:
                print(f'v {linhas.strip()}')
    except FileNotFoundError:
        print('nenhum curso registrando')


regristra_cursos('python basico-fundação brandesco')
regristra_cursos('IA renegerativa para negocios')
listas_cursos()

