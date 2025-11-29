op = 0
while (op != 3):
    print("Menu")
    print("1 - Somar dois Números")
    print("2 - Subtrair dois Números")
    print("3 - SAIR")
    
op = int(input("DIGITE UMA OPÇÃO:"))
if op == 1:
        a = int(input("Digite o Primeiro Número:"))
        b = int(input("Digite o Segundo Número:"))
        print("Resultado da soma", a + b)
elif op == 2:
        a = int(input("Digite o Primeiro Número:"))
        b = int(input("Digite o Segundo Número:"))
        print("Resultado da Subtração:", a - b)
elif op == 3:
        print("SAINDO...")
else:
        print("Opção Inválida!!!")
    