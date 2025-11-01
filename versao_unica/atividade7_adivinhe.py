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

def main():
    print(" Jogo: Adivinhe o Número ")
    numero_correto = gerar_numero()
    tentativas = 0

    while True:
        tentativa = int(input("Digite um número entre 1 e 10: "))
        tentativas += 1
        resultado = verificar_tentativa(numero_correto, tentativa)
        print(resultado)

        if resultado == "Acertou!":
            break

    print(f"\nVocê precisou de {tentativas} tentativa(s) para acertar!")

if __name__ == "__main__":
    main()
