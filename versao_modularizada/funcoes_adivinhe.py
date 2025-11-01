import random

def gerar_numero():
    return random.randint(1, 10)

def verificar_tentativa(numero_correto, tentativa):
    if tentativa < numero_correto:
        return "O número é maior!"
    elif tentativa > numero_correto:
        return "O número é menor!"
    else:
        return "Acertou!"
