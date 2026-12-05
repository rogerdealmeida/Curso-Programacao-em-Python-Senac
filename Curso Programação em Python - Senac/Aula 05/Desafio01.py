usuario =input("Você é um aluno ou Professor ? ") #input é usado para receber a entrada do usuário, nesse caso, o usuário deve informar se é aluno ou professor
if usuario == "Aluno" or usuario == "aluno" or usuario == "Professor" or usuario == "professor": #aqui o código verifica se o usuário é aluno ou professor, caso seja, a entrada será permitida
    print("Entrada Permitida") #mostre a mensagem de entrada permitida
else: #se não for aluno ou professor, a entrada será negada
    print("Entrada Negada") #mostre a mensagem de entrada negada
#== é usado para comparar se o valor da variável é igual ao valor informado pelo usuário, nesse caso, se o usuário é aluno ou professor.
#if é a condicional que verifica se a condição é verdadeira ou falsa, nesse caso, se o usuário é aluno ou professor.
# o que é uma string? uma string é uma sequência de caracteres, nesse caso, a string é "Aluno" ou "aluno" ou "Professor" ou "professor".
# o que é uma variável? uma variável é um espaço na memória do computador que armazena um valor, nesse caso, a variável é "usuario".    
