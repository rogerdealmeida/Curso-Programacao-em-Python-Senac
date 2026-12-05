idade = int(input("Idade: "))

if idade >= 18:
    documento = input("Tem documento? ")

    if documento in ("Sim", "sim"):
        print("Entrada permitida")
    else:
        print("Falta documento")
else:
    print("Idade insuficiente")