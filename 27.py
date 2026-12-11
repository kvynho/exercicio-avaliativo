usuario = input("Usuário: ")
senha = input("Senha: ")

if usuario in ("admin", "user") and senha == "1234":
	print("Acesso permitido.")
else:
	print("Acesso negado.")
