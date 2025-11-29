a = 1
positivos = 0
while (a <= 10):
    n = int(input("Digite um Número:"))
    if n > 0:
        positivos = positivos + 1
    a = a + 1
print("Contagem de números positivos:", positivos)