produto = input("Nome do produto: ")
quantidade = int(input("Quantidade: "))
preco = float(input("Preço Unitário: "))

total = quantidade*preco

print("\nResumo da compra")
print(f"Produto: {produto}")
print(f"Quantidade: {quantidade}")
print(f"Preço Unitário: R$ {preco:.2f}")
print(f"Valor total: R$ {total:.2f}")