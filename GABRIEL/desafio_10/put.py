import requests

id = 17

url = f"https://67efe7452a80b06b8896368d.mockapi.io/camisa/{id}"

data = {
    "nome": "Gabriel",
    "marca": "Nike",
    "preco": "69.00",
    "tamanho": "G"
}

response = requests.put(url, json=data)

if response.status_code == 200:
    att = response.json()
    print(f"Usuário com ID {id} foi atualizado com sucesso 😊")
    print(att)
else:
    print(f"Falha de requisição 😒: {response.status_code} {response.text}") 
    