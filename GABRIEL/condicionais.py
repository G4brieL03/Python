#   TIPOS DE DADOS MAIS "COMUNS"
# String / str = Cadeia de texto
# Integer / int = Inteiro => não decimais
# Float / Flutuante = Decimal => número quebrado
# Boolean / bool = Lógico, "é" ou "não é", verdadeiro/falso

#============== Operadores em Python =============
# + => SOMAR
# - => SUBTRAÇÃO
# * => MULT
# / => Divisão com FLOAT
# // => Divisão com INTEIRO
# ** => Exponenciação
# % => Módulo => Resto da Divisão

# else = Se Não
# if = SE



saldo = 5000 #reais
pix = 5100 #reais
limiteAdicional = True #Pessoa optou por usar o chegue especial
# SE o pix for MENOR que o saldo, então faça o pix, caso contrário exiba a messagem "Não tem saldo para dazwe o PIX!"
# SENÃO se, o saldo for menor que o pix, mas o limiteADicional for true, faça o pix com alerta: "Você fez o pix usando o seu limite...cuidado!"
if pix < saldo:
    saldo = saldo - pix #atualizar o saldo
    print("Pix realizado, o remetente está feliz.")
elif limiteAdicional == True:
    saldo = saldo - pix
    print("O pix foi realizado usando seu limite...cuidado")
else:
    print("Você não tem saldo... por favor contate um agiota")
    
    # AND = E
    # OR = OU
    # NOT = NÃO
    # ALTURA = 1.75
    # IDADE = 18 < 30
    # FICHA = LIMPA
    alturaAspirante = 1.80
    idadeAspirante = 19
    fichaLimpa = True

# vamos descobrir se altura está ENTRE 1.70 e 1.80
if alturaAspirante >= 1.70 and alturaAspirante <= 1.80:
    print("altura está na faixa")
else:
    print("não está na faixa")
    
