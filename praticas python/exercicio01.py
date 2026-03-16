nome=input("o nome de uma matéria?")
unidade=float(input("Quantas unidades tem no total?"))
aluno=float(input("Quantas unidades vc concluiu?"))

conta=(aluno/unidade)*100

print(f"no curso de {nome} vc já completou {conta:.1f}% do total")