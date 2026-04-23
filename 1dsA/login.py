loginOK = "ADM"
senhaOK = 1234

tentativas = 0
max_tentativas = 3

while tentativas < max_tentativas:
    login = input("Login:")
    senha = input("Senha:")

    if login  == loginOK and senha == senhaOK :
        print("login bem-sucedido!")
        break
else:
  print("login ou senha incorreta.")
  tentativas +=1

if tentativas == max_tentativas:
    print("número de tentativas excedido.") 