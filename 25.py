idade = int(input("Digite sua idade: "))
documento = input("Possui documento? (sim/não): ")

if idade >= 18 and documento in ("sim", "Sim"):
    print("Entrada permitida")
else:
    print("Entrada não permitida")
