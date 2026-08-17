# Exercício 32 · fechamento do Módulo 3

a = float(input("Primeiro número: "))
b = float(input("Segundo número: "))
op = input("Operação (+ - * /): ")

if op == "+":
    resultado = a + b

elif op == "-":
    resultado = a - b # complete aqui: subtração

elif op == "*":
    resultado = a * b # complete aqui: multiplicação

elif op == "/":
  if b != 0:
      resultado = a / b # complete aqui: divisão — cuidado com b == 0
  else:
    print("Operação inválida!")

else:
  print("Operação Inválida!")# complete aqui: else para operação inválida

if op in ["+", "-", "*"] or (op == "/" and b != 0):
    print(f"O resultado é {resultado:.2f}")   # complete aqui: mostre o resultado com f-string e 2 casas decimais