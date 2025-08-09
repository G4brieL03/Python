# Lista inicial de deuses
deuses = ["Zeus", "Hades", "Ares"]

# Adiciona novos deuses
deuses.append("Poseidon")  # Corrigido o nome para o correto
deuses.append("Medusa")    # Adiciona Medusa
print("Após adições:", deuses)

# Remove Hades, se existir
if "Hades" in deuses:
    deuses.remove("Hades")
    print("Hades removido.")
else:
    print("Hades não está na lista.")
print("Após remoção:", deuses)

# Substitui o segundo item da lista por 'Hermes'
if len(deuses) > 1:
    deuses[1] = "Hermes"
print("Após substituição:", deuses)

# Substitui 'Zeus' por 'Deméter', se existir
if "Zeus" in deuses:
    idx = deuses.index("Zeus")
    deuses[idx] = "Deméter"
    print("Zeus substituído por Deméter.")
else:
    print("Zeus não encontrado para substituição.")
print("Lista final:", deuses)

# Pesquisa por um deus inserido pelo usuário
pesquisa = input("Digite o nome de um deus grego: ").strip()
if pesquisa in deuses:
    print(f"{pesquisa} está na lista!")
else:
    print(f"{pesquisa} não está na lista.")
