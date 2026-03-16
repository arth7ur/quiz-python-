senha_correta="arthurk82017"
tentativas=3

while tentativas >0:
        portal=input("Qual é a senha do seu portal:")
   
        if portal=='arthurk82017':
              print("A senha está correta")
              break
        else:
            tentativas=tentativas-1
            if tentativas >0:
                  print(f"você ainda tem {tentativas} tentativas")
            else:
                  print("Suas chances acabaram! Acesso bloqueado")
                
                  
            
    
    
 