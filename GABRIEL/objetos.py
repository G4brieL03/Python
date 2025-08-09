#Atributos de um objeto
#Métodos de um objeto
#Definição de um objeto
#Blueprint/Modelo/Esquema/Planta

# nome, idade, raça, tutor

#PascalCase
#camelCase
#self = voce mesmo

class Dog:
    def __init__(self, nome, idade, raca, tutor):
        self.nome = nome
        self.idade = idade
        self.raca = raca
        self.tutor = tutor
        self.rg = None
    #comportamento = métodos = função - def
    def latir (self):
        print(f"{self.nome} 'diz': AU AU AU!")
    def descrever(self):
        print(f"{self.nome} é um cachorro de {self.idade} anos de idade da raça {self.raca}.")

dog = Dog("Tibúrcio", 10, "Poodle", "Reginaldo")
dog2 = Dog("Frederico", 2, "SRD", "Victória")
dog.descrever()
dog2.descrever()
print(dog.idade)
print(dog2.idade)
dog.latir()
dog2.latir()
alcateia = [dog, dog2]

# response.txt
# response.tokens
# response.models