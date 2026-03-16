# Código de teste (estilo antigo/Bradesco que queremos evitar)
# Desafio: Pede à IA para converter isto para o estilo Guanabara e adicionar um cálculo de ano de nascimento.

from datetime import date

# Variáveis originais
nome = "Carlos"
idade = 28

# Cálculo do ano de nascimento (Dinâmico)
ano_atual = date.today().year  # Pega 2026 automaticamente
ano_nascimento = ano_atual - idade

# Exibição com f-strings (Estilo Guanabara)
print(f'O utilizador {nome} tem {idade} anos.')
print(f'Considerando que estamos em {ano_atual}, o {nome} nasceu em {ano_nascimento}.')