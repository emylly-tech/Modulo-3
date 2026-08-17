# Exercício 27

idade = int(input("Idade: "))
estudante = input("É estudante? (s/n): ") == "s"

if (idade < 12 or idade > 65) or estudante:      # complete aqui: use or (duas ou três condições)
    print("Meia-entrada: R$ 10.00")
else:
    print("Inteira: R$ 20.00")