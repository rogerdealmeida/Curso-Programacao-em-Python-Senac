valor = int(input("Valor da compra em reais:"))
if valor <= 100:
    final = valor
elif valor <= 500:
    final = valor * 0.90
else:
    final = valor * 0.80
print(f"Preço Final: R$ {final:.2f}")