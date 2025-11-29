a = int(input("Digite o valor de A:"))
b = int(input("Digite o valor de B:"))
if a > b:
    a, b = b, a
i = a
while i <= b:
    if i % 2 != 0:
        print(i)
    i = i + 1