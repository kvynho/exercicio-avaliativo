valor_compra = float(input("Digite o valor da compra: R$ "))

if valor_compra <= 100:
	desconto = 0
elif valor_compra <= 500:
	desconto = 0.10
else:
	desconto = 0.20

valor_final = valor_compra * (1 - desconto)
print(f"Valor final: R$ {valor_final:.2f}")
