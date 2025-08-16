usuario_correto = "mandy" 
senha_correta = "2103" 

usuario = input("digite seu nome de")
senha = input ("digite senha")

if usuario == usuario_correto and senha == senha_correta: 
    print("acesso concedido, Bem - vindo.")
    
else:
     print("acesso negado, usuario e senha incorreto.")