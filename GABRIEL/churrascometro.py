#  Desafio #2 -- Churrasc-o-meter!  
#  Chegou a hora de mostrar suas habilidades como Mestre do Churrasco™!
#  Você foi convocado para organizar um churrascão de respeito e, claro, precisa garantir que ninguém fique com fome (ou sede!). 
#  Sua missão é construir um planejador de churrasco que, com base em 2 perguntas, calcule tudo o que precisa ser comprado:
#  1 - Quantos adultos vão comparecer?
#  2 - Quantas crianças vão participar?
# Pra cada adulto consome em média 300g de carne, crianças são 150g
# Pra cada adulto, calculamos de 2,5 de bebidas, 1l por criança
# Pra petisco, 200g por adulto e criança
#  Com esses dados em mãos, o sistema calcula:
#  - A quantidade total de carne (300g por adulto, 150g por criança)
#  - A quantidade de acompanhamentos (200g por pessoa, independente da idade)
#  - Bebidas alcoólicas (2,5L por adulto)
#  - Refrigerantes ou sucos (1L por criança)

#  O resultado final aparece no console, no melhor estilo checklist pré-churrasco.  

adultos = int(input("Quantos alunos vão comparecer?"))
criancas = int(input("Quantas crianças irão comparecer?"))

carne_adultos = adultos * 300
carne_criancas = criancas * 150
petisco = (adultos + criancas ) * 200
bebida_adultos = adultos * 2.5
bebida_criancas = criancas * 1
total_carnes = carne_adultos + carne_criancas

print(" O seu churrasco precisa de:")
print(f"{total_carnes/1000}Kg de carne.")
print(f"{petisco/1000}Kg de petiscos/entradas")
print(f"{bebida_adultos}L de bebidas alcoólicas para adultos, e para as crianças {bebida_criancas}L de refrigerante.")
