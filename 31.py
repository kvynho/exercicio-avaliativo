interesse = input("Interesse (tecnologia, arte ou esportes): ").strip().lower()
nivel = input("Nível (iniciante ou avançado): ").strip().lower()

if interesse in ("tecnologia", "arte") and nivel == "iniciante":
    print("Curso básico")
elif interesse in ("tecnologia", "arte") and nivel == "avançado":
    print("Curso avançado")
else:
    print("Curso geral")
