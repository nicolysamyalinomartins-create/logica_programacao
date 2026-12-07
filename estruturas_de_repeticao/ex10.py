par = 0
impar = 0
for contador in range(1,7):
    numero = int(input(f"Digite o número {contador}: "))
    if numero == (numero % 2) or 0:
        par += 1
    elif numero != (numero % 2) or 0:
        impar += 1
print(f"Quantidade de numeros pares: {par}")
print(f"Quantidade de numeros impares: {impar}")