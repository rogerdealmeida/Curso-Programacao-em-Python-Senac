#Atalhos e Comandos

#string? uma string é uma sequência de caracteres, nesse caso, a string é "Aluno" ou "aluno" ou "Professor" ou "professor".
#exemplo de string: "Aluno" ou "aluno" ou "Professor" ou "professor"

#variável? uma variável é um espaço na memória do computador que armazena um valor, nesse caso, a variável é "usuario".
#exmplo de variável: usuario =input("Você é um aluno ou Professor ? ") # nesse caso, a variável "usuario" armazena o valor informado pelo usuário.

#operador? um operador é um símbolo que realiza uma operação, nesse caso, o operador é "==" que compara se o valor da variável é igual ao valor informado pelo usuário.
#exemplo de operador: if usuario == "Aluno" or usuario == "aluno" or usuario == "Professor" or usuario == "professor": #aqui o código verifica se o usuário é aluno ou professor, caso seja, a entrada será permitida

# condicional? uma condicional é uma estrutura de controle que verifica se uma condição é verdadeira ou falsa, nesse caso, a condicional é "if" que verifica se o usuário é aluno ou professor.
#exemplo de condicional: if usuario == "Aluno" or usuario == "aluno" or usuario == "Professor" or usuario == "professor": #aqui o código verifica se o usuário é aluno ou professor, caso seja, a entrada será permitida

# input? um input é uma função que recebe a entrada do usuário, nesse caso, o input é usado para receber a entrada do usuário, nesse caso, o usuário deve informar se é aluno ou professor.
#exemplo de input: usuario =input("Você é um aluno ou Professor ?") # nesse caso, o input recebe a entrada do usuário e armazena na variável "usuario".

# If é a condicional que verifica se a condição é verdadeira ou falsa, nesse caso, se o usuário é aluno ou professor.
#exemplo de if: if usuario == "Aluno" or usuario == "aluno" or usuario == "Professor" or usuario == "professor": 
 
# ("Aluno", "professor"): é uma tupla que contém os valores "Aluno" e "professor", nesse caso, a tupla é usada para verificar se o usuário é aluno ou professor.
#exemplo de (""): ("Aluno", "professor"): é uma tupla que contém os valores "Aluno" e "professor", nesse caso, a tupla é usada para verificar se o usuário é aluno ou professor.

# Else é a condicional que verifica se a condição é falsa, nesse caso, se o usuário não é aluno ou professor.
#exemplo de else: else: #se não for aluno ou professor, a entrada será negada

# Elif é a condicional que verifica se a condição é verdadeira, nesse caso, se o usuário é aluno ou professor.
#exemplo de elif: elif usuario == "Aluno" or usuario == "aluno" or usuario == "Professor" or usuario == "professor": #aqui o código verifica se o usuário é aluno ou professor, caso seja, a entrada será permitida

# Int é uma função que converte um valor para inteiro, nesse caso, a função é usada para converter o valor informado pelo usuário para inteiro.
# exemplo de int: int("10") # nesse caso, a função converte a string "10" para o inteiro 10.

# Float é uma função que converte um valor para ponto flutuante, nesse caso, a função é usada para converter o valor informado pelo usuário para ponto flutuante.
# exemplo de float: float("10.5") # nesse caso, a função converte a string "10.5" para o ponto flutuante 10.5.

# string f é uma função que formata uma string, nesse caso, a função é usada para formatar a string informada pelo usuário.
# exemplo de string f: f"Olá, {nome}" # nesse caso, a função formata a string "Olá, " e adiciona o valor da variável nome.

#2f é uma formatação que indica que o valor deve ser exibido com 2 casas decimais, nesse caso, a formatação é usada para exibir o valor informado pelo usuário com 2 casas decimais.
#exemplo de 2f: f"Preço informado: R$ {preco:.2f}" # nesse caso, a formatação exibe o valor da variável preco com 2 casas decimais.

# And é um operador lógico que indica que ambas as condições devem ser verdadeiras, nesse caso, o operador é usado para verificar se a nota e a frequência são maiores ou iguais a 6 e 75, respectivamente.
# exemplo de and: if nota >=6 and frequencia >= 75: # nesse caso, o operador verifica se a nota é maior ou igual a 6 e a frequência é maior ou igual a 75.

#True é um valor booleano que indica que a condição é verdadeira, nesse caso, o valor é usado para indicar que a inscrição está lotada.
#exemplo de true: lotada = True # nesse caso, a variável lotada recebe o valor booleano True, indicando que a inscrição está lotada.

# if not é um operador lógico que indica que a condição deve ser falsa, nesse caso, o operador é usado para verificar se a inscrição não está lotada.
# exemplo de if not: if not lotada: # nesse caso, o operador verifica se a inscrição não está lotada, caso esteja, a mensagem "Inscrição Aberta" será exibida, caso contrário, a mensagem "Lista de Espera" será exibida.

# in é um operador lógico que indica que o valor informado pelo usuário está contido na tupla, nesse caso, o operador é usado para verificar se o turno informado pelo usuário está contido na tupla ("manhã", "tarde", "noite").
# exemplo de in: if turno in ("manhã", "tarde", "noite"): # nesse caso, o operador verifica se o turno informado pelo usuário está contido na tupla ("manhã", "tarde", "noite"), caso esteja, a mensagem "Turno Disponível" será exibida, caso contrário, a mensagem "Turno Inválido ou Indisponível" será exibida.

# not in é um operador lógico que indica que o valor informado pelo usuário não está contido na tupla, nesse caso, o operador é usado para verificar se o turno informado pelo usuário não está contido na tupla ("manhã", "tarde", "noite").
# exemplo de not in: if turno not in ("manhã", "tarde", "noite"): # nesse caso, o operador verifica se o turno informado pelo usuário não está contido na tupla ("manhã", "tarde", "noite"), caso não esteja, a mensagem "Turno Inválido ou Indisponível" será exibida, caso contrário, a mensagem "Turno Disponível" será exibida.

#for é uma estrutura de repetição que permite percorrer uma sequência de elementos, nesse caso, a estrutura é usada para percorrer a lista de vendas e calcular o total das vendas.
# exemplo de for: for venda in Vendas: # nesse caso, a estrutura percorre

#range é uma função que gera uma sequência de números, nesse caso, a função é usada para gerar uma sequência de números de 1 a 3.
# exemplo de range: for venda in range(1,4): # nesse caso, a função gera uma sequência de números de 1 a 3, e a estrutura for percorre essa sequência, incrementando a variável quantidade a cada iteração.

#while é uma estrutura de repetição que permite executar um bloco de código enquanto uma condição for verdadeira, nesse caso, a estrutura é usada para exibir o número de caixas restantes enquanto houver caixas.
# exemplo de while: while caixas > 0: # nesse caso, a estrutura while verifica se a variável caixas é maior que 0, caso seja, o bloco de código será executado, caso contrário, a estrutura while será encerrada e a mensagem "Bancada vazia" será exibida.

#break é uma instrução que permite interromper a execução de um loop, nesse caso, a instrução é usada para interromper o loop quando o pedido informado pelo usuário for igual a 3.
# exemplo de break: if pedido ==3: # nesse caso, a instrução verifica se o pedido informado pelo usuário é igual a 3, caso seja, a mensagem "Pedido Encontrado" será exibida e o loop será interrompido.

#pass é uma instrução que permite pular a execução de um bloco de código, nesse caso, a instrução é usada para pular a execução do bloco de código quando o pedido informado pelo usuário for diferente de 3.
# exemplo de pass: if pedido !=3: # nesse caso, a instrução verifica se o pedido informado pelo usuário é diferente de 3, caso seja, a instrução pass será executada e o loop continuará a execução, caso contrário, a mensagem "Pedido Encontrado" será exibida e o loop será interrompido.

#continue é uma instrução que permite pular a execução de um bloco de código e continuar a execução do loop, nesse caso, a instrução é usada para pular a execução do bloco de código quando o pedido informado pelo usuário for igual a 3.
# exemplo de continue: if pedido ==3: # nesse caso, a instrução verifica se o pedido informado pelo usuário é igual a 3, caso seja, a instrução continue será executada e o loop continuará a execução, caso contrário, a mensagem "Separar pedido" será exibida e o loop continuará a execução.

#breakpoint() é uma função que permite pausar a execução do código em um ponto específico, nesse caso, a função é usada para pausar a execução do código quando o pedido informado pelo usuário for igual a 3.
# exemplo de breakpoint(): if pedido ==3: # nesse caso, a função breakpoint() será executada e a execução do código será pausada, permitindo que o usuário inspecione o estado do programa e depure o código.

# \n é um caractere de escape que representa uma nova linha, nesse caso, o caractere é usado para pular uma linha no console.
# exemplo de \n: print("\n=== PROCESSANDO PEDIDO ===") # nesse caso, o caractere \n é usado para pular uma linha no console antes de exibir a mensagem "=== PROCESSANDO PEDIDO ===".

#Return é uma instrução que permite retornar um valor de uma função, nesse caso, a instrução é usada para retornar o valor da soma de a e b.
# exemplo de return: return resultado # nesse caso, a instrução return retorna o valor da variável resultado, que é a soma de a e b, para o ponto onde a função foi chamada.

# def é um parâmetro que indica que a função não possui parâmetros, nesse caso, a função saudacao() não possui parâmetros.
# exemplo de def: def saudacao(): # nesse caso, a função saudacao() não possui parâmetros, e ao ser chamada, exibirá a mensagem "Olá! Bem-vindo ao Senac!" no console.

#  Escopo de variavel é o contexto em que uma variável é definida e acessível, nesse caso, a variável resultado é definida dentro da função somar() e só pode ser acessada dentro dessa função.
# exemplo de escopo de variavel: def somar(a, b): # nesse caso, a variável resultado é definida dentro da função somar() e só pode ser acessada dentro dessa função.

