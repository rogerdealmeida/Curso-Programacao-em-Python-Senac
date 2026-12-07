def cadastro(nome, idade):
    print(f"Nome: {nome}, Idade: {idade}")

# Chamando a função com parâmetros posicionados
cadastro("Roger", 25)

# Chamando a função com parâmetros nomeados
cadastro(nome="Maria", idade=30)
cadastro(idade=30, nome="João")