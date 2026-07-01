# Bubble Sort é um algoritmo de ordenação simples que:

#  Compara 2 elementos vizinhos
#  Troca eles de lugar se estiverem na ordem errada
#  Repete isso várias vezes até tudo ficar ordenado

# "Empurra" os maiores valores para o final, como bolhas subindo.


numeros = [5,3,6,8,2] # Criando a lista 
print(numeros)

# Primeiro passo - comparar o valor do index[0] com o valor do index[1]
if numeros[0] > numeros[1]: # Se valor de index[0] for maior que o valor do index[1]
    numeros[0], numeros[1] = numeros[1], numeros[0] # valor de index[0] recebe valor de index[1] e vice-versa (swapp)
print(numeros)

# Segundo passo - comparar o valor do index[1] com o valor do index[2]
if numeros[1] > numeros[2]: # Se valor de index[1] for maior que o valor do index[2]
    numeros[1], numeros[2] = numeros[2], numeros[1] # valor de index[1] recebe valor de index[2] e vice-versa (swapp)
print(numeros)

# Terceiro passo - comparar o valor do index[2] com o valor do index[3]
if numeros[2] > numeros[3]: # Se valor de index[2] for maior que o valor do index[3]
    numeros[2], numeros[3] = numeros[3], numeros[2] # valor de index[2] recebe valor de index[3] e vice-versa (swapp)
print(numeros)

# Quarto passo - comparar o valor do index[3] com o valor do index[4]
if numeros[3] > numeros[4]: # Se valor de index[3] for maior que o valor do index[4]
    numeros[3], numeros[4] = numeros[4], numeros[3] # valor de index[3] recebe valor de index[4] e vice-versa (swapp)
print(numeros)

# Simplificando usando for percorre o array 1 vez
for i in range(len(numeros) - 1):
    if numeros[i] > numeros[i+1]:
        numeros[i], numeros[i+1] = numeros[i+1], numeros[i]
    print(numeros)

# Agora adicionando mais passadas, quantidade de passadas é igual ao tamanho do array - 1
passada = 1
for n in range(len(numeros) -1):
    for i in range(len(numeros) - 1):
        if numeros[i] > numeros[i+1]:
            numeros[i], numeros[i+1] = numeros[i+1], numeros[i]
            print("Passada número",passada , numeros)
            passada += 1
            
                
# ------------------------------------------------------------------------------------------

# ------------------------------------------------------------------------------------------

## Código otimizado
for passada in range(len(numeros) - 1):

    for i in range(len(numeros) - 1 - passada): # Para cada passada, diminui o último index do array, já que em cada passada, o maior valor sempre vai para o último índex.
        if numeros[i] > numeros[i + 1]:
            numeros[i], numeros[i + 1] = numeros[i + 1], numeros[i]

print("Lista Ordenada")
print(numeros)
    
        
# ------------------------------------------------------------------------------------------

# ------------------------------------------------------------------------------------------

    #adicionando prints para melhor entendimento
#  [0,1,2,3] = ( 4 (   5   ) - 1)
for passada in range(len(numeros) - 1):
    print("Passada", passada + 1) #Toda vez que passar aqui, print (passada + 1) começa em "0" por isso o "+1"
    
    #Lista começa 5 - 1.
    # Cada ciclo completo do primeiro for, o número com maior valor dentro da lista [numeros] é jogado para última posição, portando, na segunda passada, não precisamos acessar a última possição, pois já está com o maior valor.
    #        (4,3,2,1)(   5   ) - 1 -(0,1,2,3))
    for i in range(len(numeros) - 1 - passada): #lista começa com 4, cada vez que passa no for de fora diminui 1.
        print(f"Comparando índices {i} e {i+1}") #Printa ("Comparando índices" (0 ou 1 ou 2 ou 3) "e" (1 ou 2 ou 3 ou 4))

        if numeros[i] > numeros[i + 1]: # Aqui estamos comparando se o valor do primeiro elemento acessado é maior que o valor do segundo elemento acessado.
               
            # Aqui vamos trocar o valor do primeiro elemento acessado com o valor do segundo elemento acessado (estamos alterando os valores e não os índece). Os índeces continuam os mesmos (0,1,2,3). Estamos alterando são os valores que estão salvos em cada índice.
            numeros[i], numeros[i + 1] = numeros[i + 1], numeros[i] #estamos reatribuindo os valores dos elemento acessados, o i é dinâmico, cada vez que passa pelor for vale um número diferente, então acessamos esses 2 elementos e reatribuimos os valores desses elementos trocadondo os valores deles.
            print("Troca feita:", numeros, "\n") # Printa "Troca feita: + [lista]" < Agora alterada
        else: # Se não
            print("Sem troca:", numeros, "\n") # Printa "Sem troca: + [lista]"

print("Lista Ordenada")
print(numeros) # Printa a [lista]
    
# ------------------------------------------------------------------------------------------

# ------------------------------------------------------------------------------------------

numeros = [5, 3, 6, 8, 2]

trocou = True

while trocou:
    trocou = False

    for i in range(len(numeros) - 1):
        print("Comparando os índices", i, "e", i + 1)

        if numeros[i] > numeros[i + 1]:
            print("Trocando o elemento do índice", i, "com o do índice", i + 1)

            numeros[i], numeros[i + 1] = numeros[i + 1], numeros[i]
            trocou = True
        else:
            print("Passada sem troca")

        print(numeros)

    if trocou:
        print("Teve troca nessa passada\n")
    else:
        print("Não teve troca. Lista ordenada.\n")