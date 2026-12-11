placa = input("Digite uma placa (ex: ABC1234): ")

letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numeros = "0123456789"

primeiras_letras = True
ultimos_numeros = True

if len(placa) != 7:
    primeiras_letras = False
    ultimos_numeros = False
else:
    for caractere in placa[:3]:
        if caractere not in letras:
            primeiras_letras = False

    for caractere in placa[-4:]:
        if caractere not in numeros:
            ultimos_numeros = False

if primeiras_letras and ultimos_numeros:
    print("Placa válida")
else:
    print("Placa inválida")
