# Cadastro de Produtos
# Peça o nome e preço de 5 produtos usando um laço for.
# Ao final, exiba o nome de todos e a soma total dos preços.

produtos = []
total = 0

for i in range(5):
    nome = input(f"Digite o nome do {i+1}º produto: ")
    preco = float(input(f"Digite o preço do {i+1}º produto: R$ "))
    produtos.append((nome, preco))
    total += preco

print(" Lista de Produtos Cadastrados ")
for nome, preco in produtos:
    print(f"- {nome}: R$ {preco:.2f}")

print(f"Soma total dos preços: R$ {total:.2f}")