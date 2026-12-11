senha = input("Digite uma senha: ")

valida = len(senha) >= 6 and any(caractere in "0123456789" for caractere in senha)

if valida:
    print("Senha válida")
else:
    print("Senha inválida")
