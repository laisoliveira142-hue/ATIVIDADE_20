# crie um programa que solicite ao usuário um nome e uma senha. Se o nome for "admin" e a senha for "1234", mostre a mensagem “Login realizado com sucesso!”. Caso contrário, exiba “Usuário ou senha incorretos.”

usuario= input("digite o nome do usuario:")
senha= int(input("Digite sua senha: "))
if usuario == "admin":
    if senha == 1234:
        print("Login realizado com sucesso")
else:
    print("Senha ou nome de usúario incorreto")