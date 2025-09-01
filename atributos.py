import os 


#Abrindo o arquivo no modo escrita 
arquivo =  open ('exemplo.txt', 'w')

#exibindo os atributos do arquivo 
print ("Nome do arquivo:", arquivo.name)
print ("Modo de abertura:", arquivo.mode)
print ("Arquivo está fechado?:", arquivo.closed)

#escrevendo no arquivo 
arquivo.write ("Olá,munndo!")

#Fechando o arquivo 

arquivo.close ()

#Verificando se o arquivo está fechado
print("Arquivo está fechado?", arquivo.closed)

#exibindo caminhos relativo e absoluto

relpath = os.path.relpath('exemplo.txt')
abspath = os.path.abspath('exemplo.txt')

print("Caminho relativo:", relpath)
print("Caminho absoluto:", abspath)