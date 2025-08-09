#IMC
peso = float(input("Qual seu peso?").replace(",","."))
altura = float(input("Qual é o sua altura?").replace(",","."))

imc = peso / altura ** 2
print(f"O seu IMC é: {imc:.2f}")