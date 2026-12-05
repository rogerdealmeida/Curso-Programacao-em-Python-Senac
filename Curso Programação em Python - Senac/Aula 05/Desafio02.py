letra = input("Digite uma letra minúscula:")
if len(letra) != 1:
    print("Digite apenas um caractere")
elif letra in "aeiou":
    print("É Vogal")
else:
    print("Não é vogal")