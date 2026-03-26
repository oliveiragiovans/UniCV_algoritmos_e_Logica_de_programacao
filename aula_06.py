import subprocess

def somar(valor1, valor2):
    return valor1 + valor2

def subtrair(valor1, valor2):
    return valor1 - valor2

def multiplicar (valor1, valor2):
    return valor1 * valor2

def dividir (valor1, valor2):
    if valor2 != 0:
        return valor1/valor2
    else:
        print ('Impossível Dividir por zero')

continuar = 'S'

while (continuar == 'S'):
    subprocess.run('cls', shell=True)
    print(f'Programa calculadora em Python')
    print(f'Informe os dois valores a serem calculados')

    ValorA = float(input("Valor 1: "))
    ValorB = float(input("Valor 2: "))

    print('Escolha a operação')
    print(f'1 - Somar')
    print(f'2 - Subtrair')
    print(f'3 - Multiplicar')
    print(f'4 - Dividir')

    operacao = int(input("Digite a operação: "))
    resultado = None

    if operacao == 1:
        resultado = somar(ValorA, ValorB)
    elif operacao == 2:
        resultado = subtrair(ValorA, ValorB)
    elif operacao == 3:
        resultado = multiplicar(ValorA, ValorB)
    elif operacao == 4:
        resultado = dividir(ValorA, ValorB)

    print(f'O resultado é {resultado: .2f}')

    continuar = input('Deseja continuar? [S/N]')