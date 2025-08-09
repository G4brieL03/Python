# Dicionário é uma estrutura de daos em python, organizada em CHAVES (KEYS) e VALORES (VALUES).
# {} 
brasil = {
    "nome": "Brasil",
    "capital": "Brasilia",
    "tamanho": 8.52, #Em milhôes de km²
    "idiomas": ["português", "libras"],
    "curiosidade": "Maior floresta tropical do MUNDO",
    "bandeira": "brasil.png"
}

print(brasil["nome"])
print(brasil["capital"])

# FOR em listas... percorria a lista inteira
for coisa in brasil:
    print(brasil[coisa])

for coisa in brasil:
    print(f"{coisa}: {brasil [coisa]}")

for chave, valor in brasil.items():
    print(f"{chave}: {valor}")

print(brasil.get("presidente", "Tibúrcio"))

#add no dicionário
brasil["presidente"] = "Getulio Vargas"

#modificar
#Várias de uma vez só
brasil.update({"preseidente": "Tibúrcio II"})

#um por vez
brasil["presidente"] = "Tibúrcio III"

#remover valores
del brasil ["presidente"]

#Loops em dicionários por valores OU chaves
for chave in brasil.keys():
    print(chave)

for valor in brasil.values():
    print(valor)

print(brasil)
print("=====Características do Brasil=====")
for chave, valor in brasil.items():
    print(f"{chave}: {valor}")
    