a = - 1
soma = 0
qtd = 0
pares = 0
maior = None
menor = None
while n != 0:
    n = int(input("Digite um Número(0 PARA PARAR):"))
    if n != 0:
        soma = soma + n
        qtd = qtd + 1
    elif n % 2 == 0:
        pares = pares + 1
    elif maior == None or n > maior:
        maior = n
    elif menor == None or n < menor:
        menor = n
    else:
        media = soma / qtd
print("Quatidade Digitada:", qtd)
print("Média", media)
print("Maior Número", maior)
print("Menor Número", menor)
print("Quantidade dos Pares", pares)

    