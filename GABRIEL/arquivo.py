# Abrir um arquivo de texto
# automaticamente fecha o arquivo após o fim da operações ou operaçoes
# with open("meuarquivo.txt", encoding="UTF-8") as arquivo:
#     conteudo_arquivo = arquivo.read()
#     print(conteudo_arquivo)

# with open("meuarquivo.txt", encoding="UTF-8", mode="a") as arquivo:
#     arquivo.write("tudo certo?")

    # planetas = {"terra": "Tem muita água", "marte": "O planeta vermehlo", "jupiter": "O maior gasoso do sistema solar"}

    # with open("palavras.txt", mode="a", encoding="UTF-8") as arquivo:
    #    for nome, desc in planetas.items():
    #        arquivo.write(f"{nome}:{desc},\n")


# texto = "marte: Planeta vermelho"
# planeta, desc = texto.split(":")
# print(planeta, desc)

palavras = {}
with open("palavras.txt", mode="r", encoding="UTF-8") as file:
    conteudo = file.readlines()
    print(conteudo)
    for linha in conteudo:
        linha = linha.strip().replace(",","") #remove o \n em todas as linhas.
        print(f"Conteúdo da linha: {linha}")
        chave, valor = linha.split(":", 1) #too many values to unpack
        print(f"{chave} | {valor}")
        palavras[chave] = valor
print(palavras)

import json
with open("planetas.json", mode="w", encoding="UTF-8") as file:
    json.dump(palavras, file, ensure_ascii=False, indent=4)

#Leitura de JSON, automaticamente um dicionário.
with open("planetas.json", mode="r", encoding="UTF-8") as file:
    planetas_do_json = json.load(file)
    print(planetas_do_json)
    print(planetas_do_json["terra"])
