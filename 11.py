# Exercício 11
# Antes de executar, minhas previsões:
# - 2 + 3 * 4   -> 14, pois a multiplicação vem antes da soma (3 * 4 = 12; 2 + 12 = 14)
# - (2 + 3) * 4 -> 20, pois os parênteses forçam a soma primeiro (2 + 3 = 5; 5 * 4 = 20)

sem_parenteses = 2 + 3 * 4
com_parenteses = (2 + 3) * 4

print("2 + 3 * 4   =", sem_parenteses)
print("(2 + 3) * 4 =", com_parenteses)

print("Previsão 1 confirmada!" if sem_parenteses == 14 else "Previsão 1 incorreta.")
print("Previsão 2 confirmada!" if com_parenteses == 20 else "Previsão 2 incorreta.")

print()
print("Comparação:", sem_parenteses, "!=", com_parenteses)
print("Os resultados são diferentes porque os parênteses mudam a ordem das operações.")
print("Sem parênteses, a multiplicação tem precedência sobre a soma.")
print("Com parênteses, a soma entre eles é feita primeiro.")