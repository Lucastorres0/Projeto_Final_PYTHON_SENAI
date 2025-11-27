import mod_inputs
import finaliza_programa
import letreiro
import config
import pyfiglet

def mensagem(media):
    config.limpa_tela()
    print(letreiro.banner_pagga("RESULTADO"))
    if media >= 6:
        print(f"= \033[32m{media}\033[0m")
    else:
        print(f"= \033[31m{media}\033[0m")

def main():
    sair_programa = True
    while sair_programa:
        config.limpa_tela()
        print(letreiro.banner_pagga("MÉDIA-ALUNOS"))
        
        num1 = mod_inputs.inp_float("Digite a primeira nota: ")
        num2 = mod_inputs.inp_float("Digite a segunda nota: ")
        num3 = mod_inputs.inp_float("Digite a terceira nota: ")
        media = (num1 + num2 + num3) / 3

        mensagem(media)

        sair_programa = finaliza_programa.finaliza_programa(
            "Digite S (Voltar para o MENU) ou N (Nova MÉDIA): "
        )

if __name__ == "__main__":
    main()