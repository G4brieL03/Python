print("Olá, mundo!")
print("Tchau, mundo!")
#Texto corrido precisa estar entre ""ou ''
#Comentário: Digitar o hahtag ou o atalho CTRL+;
#Variável=> "Caixas" que irão armazenar valores que PODEM ser alterados depois.
nome_pet = "Chapado"
idade_pet = "14" #em anos
tutor_pet = "Gabriel"
# snake_case
# Não pode COMEÇAR com números
# Não pode usar palavras especiais/reservadas (if, for, dict, list, def, tuple)

#  F String = Mesclar texto "corrido"/estático com conteúdo dinâmico/variáveis
#Template String
print(f"O pet {nome_pet} tem {idade_pet} anos de idade e seu tutor é o {tutor_pet} ")

num1 = input("Digite um número:")
num2 = input("Digite outro número:")
print(num1 + num2)