arquivo=open('arquivo.txt','w')

arquivo.write('curso python \n')
arquivo.write('aula prática')
arquivo.close()

#leitura de arquivo

leitura=open('arquivo.txt','r')
print(leitura.read())
leitura.close()