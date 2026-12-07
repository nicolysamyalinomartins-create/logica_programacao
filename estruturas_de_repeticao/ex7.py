maior_0 = 0
menor_0 = 0
for contador in range(1,7):
    numero = int(input(f"Digite o número {contador}: "))
    if numero > 0:
        maior_0 += 1
    elif numero < 0:
        menor_0 += 1
print(f"Quantidade de numeros positivos: {maior_0}")
print(f"Quantidade de números negativos: {menor_0}")