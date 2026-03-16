#modulo sys para quebra o codigo de acordo com a pergunta
import sys
print("Seja muito bem vindo ao quiz do Arthur!")
per=input("Quer começar? (s/n)").lower()

#verifica se quer começar o quiz ou n
if per !="s": 
   sys.exit()

pontos=0
#.lower() faz com que toda letra minuscula seja lida como maiuscula  
print("Começando...")
print("Quem densevolvel o jogo EA fc26 (fifa)? \n (A) rocktas games \n (B) ubisoft \n (C) activision \n (D) EA \n ")
resp1=input("resposta: ").lower()

if resp1 =="d":
   print("Você acertou!")
   pontos += 1

else:
   print("Você errou!")

print("Qual time tem um jogador que foi bola de ouro no ano de 2025? \n (A) PSG \n (B) Asto vila \n (C) real madrid \n (D) chelse ")
resp2=input("resposta: ").lower()

if resp2 == "a":
   print("Você acertou!")
   pontos += 1     
   #o += soma igua so ocupa menos espaço

else:
   print("Você errou!")

print("Quem é o protagonista de rdr2? \n (A) Arthur Morgan \n (B) Jonh maston \n (C) Dutch \n (D) Charles")
resp3=input("resposta: ").lower()

if resp3 == "a":
   print("Você acertou!")
   pontos += 1

else:
   print("você errou!")

#/3 pra pontuação maxima que pode fazer
print(f"Quiz acabou .... Pontuação: {pontos}/3")

if pontos >=3:
   print("você é um metres dos games!")

elif pontos <=2:
   print("ta bom ,mas pode melhorar!")

else:
   print("Você foi horrivel ,va joga mais!")
