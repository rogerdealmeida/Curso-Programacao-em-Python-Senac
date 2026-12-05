for pedido in range(1,6): #aqui o código percorre a sequência de números de 1 a 5, nesse caso, a sequência é usada para verificar se o pedido informado pelo usuário está contido na sequência.
    print("Conferindo pedido" , pedido) # exibe a mensagem "Conferindo pedido" seguida do número do pedido
    if pedido ==3: #aqui o código verifica se o pedido informado pelo usuário é igual a 3, caso seja, a mensagem "Pedido Encontrado" será exibida e o loop será interrompido.
        print("Pedido Encontrado") # exibe a mensagem "Pedido Encontrado"
        continue # interrompe a iteração atual e passa para a próxima iteração do loop
    print("Separar pedido", pedido) # exibe a mensagem "Separar pedido" seguida do número do pedido, caso o pedido não seja igual a 3