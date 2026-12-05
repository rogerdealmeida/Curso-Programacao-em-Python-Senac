quantidade = 0
total = 0
for venda in range(1,4):
    valor = int(input("Valor de venda: R$ "))
    quantidade = quantidade +1
    total = total + valor
    print("Vendas Registradas:" , quantidade)
    print("Total em reais: R$ ", total)