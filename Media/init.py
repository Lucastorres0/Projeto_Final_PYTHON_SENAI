import login
import menu_principal
import letreiro

print("\nSeja bem vindo ao sistema\n")
print(letreiro.banner_pagga("MÉDIA-NOTAS"))
acesso = login.main()
if acesso:
    menu_principal.main()

print("\nObrigado por utilizar o sistema! Até a próxima!..")