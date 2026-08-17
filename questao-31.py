import random

opcoes = ["pedra", "papel", "tesoura"]
computador = random.choice(opcoes)
jogador = input("pedra, papel ou tesoura? ").lower()

print(f"Computador jogou: {computador}")

if jogador == computador:
    print("Empate!")
elif (jogador == "pedra" and computador == "tesoura") or \
     (jogador == "papel" and computador == "pedra") or \
     (jogador == "tesoura" and computador == "papel"):
    print("Você ganhou!")
else:
    print("Você perdeu!")