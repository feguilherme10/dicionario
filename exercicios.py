produto = {}

produto["nome"] = input("Digite o nome do produto: ")
produto["preco"] = float(input("Digite o preço do produto: "))
produto["estoque"] = int(input("Digite a quantidade em estoque: "))
produto["categoria"] = input("Digite a categoria do produto: ")

print("\nProduto cadastrado:")
print(produto)

print("Nome do produto:", produto["nome"])

print("Preço do produto:", produto["preco"])