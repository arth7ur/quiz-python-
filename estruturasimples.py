A=int(input("Qual o valor da letra A? "))
B=int(input("Qual o valor da letra B? "))

if(A > B):
   guarda= A ;
   A = B;
   B = guarda;

print(f"O valor da letra A é {A} \n O valor da letra B é {B}") 