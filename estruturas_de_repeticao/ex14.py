codigo = int(input("Digite o código numérico: "))
while codigo != 2468:
    print("Código incorreto")
    codigo = int(input("Digite o código numérico: "))
while codigo == 2468:
    print("Acesso liberado")
    break