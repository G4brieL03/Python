# Lista de deuses gregos
deuses = ["Zeus", "Prometheus", "Hades", "Ares"]
print(deuses) # imprimir TODA a sua lista.
print(deuses [0])
print(deuses [2])
#print(deuses [4]) #erro IndexError => acessou elementos que não existem na lista.

# Métodos ou funções para manipular (ass, remover, substituir, tamanho) as listas

deuses.append("Poisedon") #Adicionamos um novo deus na lista deuses
print(deuses)
deuses.append("Medusa")
deuses.remove("Hades") #Remoção de valores
print(deuses)
deuses[1] = "hermes" #Substituição
print(deuses)

#descobrir o índice
print(deuses.index("Zeus"))
idx = deuses.index("Zeus")
deuses [idx] = "Deméter"

#descobrir se algo está na lista
pesquisa = input ("Difite o nome de um deus grego:")
if pesquisa in  deuses:
    print(f"{pesquisa} está na lista!")
else:
    print(f"{pesquisa} não está na lista!")

deuses.insert(0, "Cronos")
print(deuses)

# Stack Overflow
# Yahoo resposta 