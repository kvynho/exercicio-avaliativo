produto = input("Nome do produto: ")
quantidade = int(input("Quantidade: "))
preco_unitario = float(input("Preço unitário: R$ ").replace(",", "."))

valor_total = quantidade * preco_unitario

print("\nResumo da compra")
print(f"Produto: {produto}")
print(f"Quantidade: {quantidade}")
print(f"Preço unitário: R$ {preco_unitario:.2f}")
print(f"Valor total da compra: R$ {valor_total:.2f}")
