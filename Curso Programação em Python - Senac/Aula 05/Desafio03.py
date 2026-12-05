
idade = int(input("Digite a idade:"))
documento = input("Trouxe documento ?")
if idade >= 18 and documento in ("sim", "Sim"):
    print("Entrada permitida")
else:
    print("Entrada negada")