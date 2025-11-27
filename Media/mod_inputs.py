def inp_float(mensagem):
    valida = True
    while valida:
        try:
            inp = float(input(mensagem).replace(",", "."))
            valida = False
        except:
            print("Campo inválido!")
    return inp

def inp_str(mensagem):
    valida = True
    while valida:
        try:
            inp = str(input(mensagem))
            valida = False
        except:
            print("Campo inválido!")
    return inp

def inp_int(mensagem):
    valida = True
    while valida:
        try:
            inp = int(input(mensagem))
            valida = False
        except:
            print("Campo inválido!")
    return inp
