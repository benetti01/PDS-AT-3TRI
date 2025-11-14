import random

def jogo_adivinhacao():
    numero_secreto = random.randint(1,100)
    contador_tentativas = 0
    acertou = False

    nome=input("Digite seu nome:")
    print(f"Bem-vindo ao jogo {nome}!")
    print("Tente adivinhar o número secreto!")
    print("Dica: O número secreto está entre 1 a 100")

    while not acertou:
        chute = int(input("Digite seu chute: "))
        contador_tentativas += 1

        if chute == numero_secreto:
            acertou = True
            print(f"Parabéns {nome}! Você acertou o número {numero_secreto} em apenas {contador_tentativas} tentativas.")
        elif chute < numero_secreto:
            print("O número secreto é maior que seu chute.")
        else:
            print("O número secreto é menor que seu chute.")

jogo_adivinhacao()