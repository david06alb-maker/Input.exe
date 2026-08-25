def validar_senha(senha_correta):
    tentativas = 3

    while tentativas > 0:
        senha = input("Digite a senha: ")

        if senha == senha_correta:
            print("Acesso permitido!")
            return

        tentativas -= 1
        print("Senha incorreta.")

    print("Acesso bloqueado!")

validar_senha("1234")