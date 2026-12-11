caractere = input("Digite um caractere: ")

if caractere in "abcdefghijklmnopqrstuvwxyz":
    print("Letra")
elif caractere in "0123456789":
    print("Número")
else:
    print("Outro símbolo")
