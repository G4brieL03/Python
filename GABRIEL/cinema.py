idade = int(input("Qual é a sua idade?"))
if idade >= 65:
    print("O/A Sr./Sra. não pagará o ingresso!")
elif idade < 18:
    print("Menor de idade não paga ingresso!")
else:
    print("O/A Rapaz/Moça pagará ingresso!")