a = 1
n = int(input("Digite um Número:"))
if n <= 1:
    print("Não é Primo")
else:
    a = 2
    primo = True
while a < n:
    if n % a == 0:
        primo = False
        break
    a = a + 1
    if primo:
        print("É Primo")
    else:
        print("Não é Primo")