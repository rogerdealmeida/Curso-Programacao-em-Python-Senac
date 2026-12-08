def total_compra(quantidade, preco_unitario):
    return quantidade * preco_unitario

def salario_final(salario_base, bonus):
    return salario_base + bonus


# Calculando o valor da compra
compra = total_compra(5, 20)

# Calculando o salário final
salario = salario_final(2500, 500)

# Exibindo os resultados
print("Total da compra: R$", compra)
print("Salário final: R$", salario)