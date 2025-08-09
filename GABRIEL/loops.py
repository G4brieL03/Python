# frutas = ["maça","morango","laranja","manga","goiaba"]

# print("=======================")
# FOR = PARA
# for fruta in frutas:
#     print(frutas)

# PARA CADA ITEM DO GRUPO FAÇA TAL COISA....
# texto_lista = ["ford", "honda", "Fiat", "ChevroleTT"]
# for palavra in texto_lista:
#     print(palavra.capitalize()) #Capitalize serve para deixar a primeira letra maiuscula.


# IRONBERG CT
# ROSCA DIRETA - 12 VEZES
# for repeticao in range(1,13):   #Range: intervalo 0 a 13 = ele ficará 12
#     print(f"Estou fazendo a ROSCA nº {repeticao}")
# Usamos o range quando sabemos o número de vezes que queremos executar o loop.
# FOR PARA FINS PREVISIVEIS

# import random #módulo do python para aleatoriadade.
#Slot machine / tirgrinho

# tentativas =  int(input("Você vai jogar quantas vezes? (Cada jogada R$ 2)"))

# for aposta in range (1,11):
#     digito1 = random.randint(1,9)
#     digito2 = random.randint(1,9)
#     digito3 = random.randint(1,9)
#     if digito1 == 7 and digito2 == 7 and digito3 == 7:
#         print(f"🎉 PARABÉNS VOCÊ TIROU O JACKPOT!🎉")
#     else:
#         print(f"Você tirou: {digito1} {digito2} {digito3} 💸")


# WHILE = ENQUANTO
# ENQUANTO ESCOLHA FOR DIFERENTE DE SAIR....
# escolha = ""
# while escolha != "SAIR":
#     #FAÇA ESTA AÇÃO
#     escolha = input("Digite SAIR para sair do sistema").upper().strip()

# jackpot = False #Não saiu o jacpot AINDA
# tentativas = 0
# while jackpot != True:
#         tentativas += 1
#         digito1 = random.randint(1,50)
#         digito2 = random.randint(1,50)
#         digito3 = random.randint(1,50)
#         if digito1 == 1 and digito2 == 2 and digito3 == 3:
#             print(f"🎉 PARABÉNS VOCÊ TIROU O JACKPOT EM {tentativas} TENTATIVAS! 🎉")
#             jackpot = True
#         else:
#             print(f"Você tirou: {digito1} {digito2} {digito3} 💸")
    


# if escolha == "SAIR":
#    quit() #FECHA O SISTEMA
# else:
#    print("Digite SAIR para sair do sistema")

#1. Faça um loop que irá somar todos os números de 1 até 100, ao final dê um print na soma.
#Dica1: Faça uma variavel chamada soma e incie com 0
#Dica2: Faça um loop for com rang (101)
#Dica3: Faça a soma dentro do loop FOR

# soma = 0
# for numero in range(101):
#     #Realizar a soma
#     soma += numero
#     # Print da soma
#     print(soma)

#2. Considere a seguinte lista [1,5,7,55,10,30]
# Faça um loop que irá resgatar o MAIOR número dessa lista.
#
# lista = [1,5,7,55,30,9]
# maior = 0
# for num_atual in lista:
#     if num_atual >= maior:
#         maior = num_atual
# print(maior)             

# 3.
# Considere a seguinte lista [10, 15, 20, 33, 99, 1022]
# Percorrer (fazer um loop) a lista e contar quantos números são pares e quantos são impares
# O número é par quando: 10 % 2 = 0 (quando o resto da divisão por 2 for igual a 0)
# O número é impar quando: 9 % 2 = 1 (quando o resto da divisão for igual a 0)
#Dica1: Criar duas variáveis cont_par, cont_impar, as duas começam com o valor 0
#Dica2: Faça um IF dentro do loop para descobrir se o num atual é par ou impar, acrescenta os contadores condforme o resultado

# listaa = [10, 15, 20, 33, 99, 1022]
# num_par = 0
# num_impar = 1
# for num_atual in listaa:
#      if (num_atual % 2) == 0:
#          print(f"{num_atual} é par!")
#          num_par += 1
#      else:
#          print(f"{num_atual} é impar!")
#          num_impar += 1
#  print(f"Há {num_par} números pares e {num_impar} números ímpares")

#4.
# Considere a seguinte lista de notas [3,4,10,5,7,9,5,4,3]
# Contar número de aprovados e reprovados
# Critérios nota >= 7, aprovado
# Caso contrário, reprovado, abraços!
# if nota_atual >= 7 então aprovados ++ 1, reprovado += 1

lista = [3,4,10,5,7,9,5,4,3]
num_aprovados = 0
num_reprovados = 0
media = 7
for num_notas in lista:
    if (num_notas >= media):
        print(f"{num_notas} Você foi aprovado!")
        num_aprovados += 1
    else:
        print(f"{num_notas} Você foi reprovado!")
        num_reprovados += 1
print(f"Temos {num_aprovados} aprovados, e {num_reprovados} reprovados.")