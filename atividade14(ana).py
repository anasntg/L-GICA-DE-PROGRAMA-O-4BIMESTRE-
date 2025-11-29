import random
segredo = random.randint(1, 20)
palpite = 0
while palpite != segredo:
    palpite = int(input("Tente Adivinhar o número de 1 a 20:"))
print("Você Acertou!")