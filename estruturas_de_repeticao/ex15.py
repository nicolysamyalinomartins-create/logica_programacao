soma = 0
n = int(input("Digite um númnero (0 pra encerrar): "))

while n != 0:
    soma = soma + n
    n = int(input("Digite um númnero (0 pra encerrar): "))
print("A soma total é: " , soma)