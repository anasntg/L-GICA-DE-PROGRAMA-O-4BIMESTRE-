a = 1
n = int(input("Digite um Número para ver seu fatorial:"))
fat = 1
while (a <= n):
    fat = fat * a
    a = a + 1
print("Fatorial de", n, "é", fat)