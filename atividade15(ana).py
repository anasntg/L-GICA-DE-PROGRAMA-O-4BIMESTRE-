soma = 0
n = 0
while (n >= 0):
    n = int(input("Digite um Número(NEGATIVO PARA PARAR)"))
    if n >= 0:
        soma = soma + n
print("Soma dos Positivos:", soma)