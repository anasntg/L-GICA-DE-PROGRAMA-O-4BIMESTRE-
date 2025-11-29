a = 1
soma = 0
idade = -1
while (idade != 0):
    idade = int(input("Digite uma Idade:"))
    if idade != 0:
        soma = soma + idade
        a = a + 1
    if a > 0:
        media = soma / a
        print("Média das Idades:", media)
    else:
        print("Nenhuma Idade foi Digitada.")