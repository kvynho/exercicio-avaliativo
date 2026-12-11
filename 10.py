# Exercício 10
# Antes de executar, minha resposta: o resultado será 14,
# porque a multiplicação tem precedência sobre a soma: 3 * 4 = 12 e 2 + 12 = 14.

resultado = 2 + 3 * 4
print("Resultado da expressão 2 + 3 * 4:", resultado)

# Confirmação da previsão
previsao = 14
print("Previsão confirmada!" if resultado == previsao else "Previsão incorreta.")