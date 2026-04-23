usuario_cadastrado = "admin"
senha_cadastrada = "1234"

usuario = input("Digite o usuário: ")
senha = input("Digite sua senha:" )

if usuario == usuario_cadastrado and senha == senha_cadastrada :
    print("Acesso concedido! Bem-Vindo .")
else:
    print("Acesso negado")