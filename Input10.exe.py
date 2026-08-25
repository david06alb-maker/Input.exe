def somar_pares(inicio, fim):
    soma = 0
    for i in range(inicio, fim + 1):
        if i % 2 == 0:
            soma += i
    return soma

inicio = int(input("Início: "))
fim = int(input("Fim: "))
print("Soma dos pares:", somar_pares(inicio, fim))