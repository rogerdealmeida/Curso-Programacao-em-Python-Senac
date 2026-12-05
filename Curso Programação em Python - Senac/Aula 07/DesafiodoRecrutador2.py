estoque = 3 #Atividade 2 | A loja consegue atender?
pedido = 4 
if pedido <= estoque: #if é uma estrutura condicional que verifica se a condição é verdadeira
    estoque = estoque - pedido
    print("Venda realizada com sucesso!")
else: #else é executado quando a condição do if não é satisfeita
    print("Estoque insuficiente para realizar a venda.")
print(estoque)