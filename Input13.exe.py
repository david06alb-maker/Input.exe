def mostrar_primos(inicio, fim):
    for numero in range(inicio, fim + 1):
        primo = True

        if numero < 2:
            primo = False
        else:
            for i in range(2, numero):
                if numero % i == 0:
                    primo = False
                    break

        if primo:
            print(numero)

inicio = int(input("Início: "))
fim = int(input("Fim: "))
mostrar_primos(inicio, fim)