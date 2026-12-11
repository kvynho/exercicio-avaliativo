cargo = input("Digite o cargo (admin, editor, visitante): ").strip().lower()
acao = input("Digite a ação (ler, editar, excluir): ").strip().lower()

cargos_validos = ("admin", "editor", "visitante")
acoes_validas = ("ler", "editar", "excluir")

if cargo not in cargos_validos:
    print("Cargo inválido")
elif acao not in acoes_validas:
    print("Ação inválida")
elif cargo in ("admin",) or (cargo == "editor" and acao in ("ler", "editar")) or (cargo == "visitante" and acao in ("ler",)):
    print("Permissão concedida")
else:
    print("Permissão negada")
