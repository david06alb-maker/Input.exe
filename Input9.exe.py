def contar_pares(inicio, fim):
    quantidade = 0
    for i in range(inicio, fim + 1):
        if i % 2 == 0:
            quantidade += 1
    return quantidade

inicio = int(input("Início: "))
fim = int(input("Fim: "))
print("Quantidade de pares:", contar_pares(inicio, fim))