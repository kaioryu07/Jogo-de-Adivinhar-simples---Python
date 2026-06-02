#Modifiquei
import random
acertos = []

def menu():
    print('''===== JOGO DE ADVINHAÇÃO ======
1. Jogar
2. Histórico
3. Sair''')

def jogar():
    print(''''====== Tente Advinhar o Número entre 1 e 100 ======
                Você tem 12 chances!''')

    nmr_secreto = random.randint(1, 100)
    chance = 12
    try:
        while True:
            tentativa = int(input('Digite um número: '))
            if tentativa == nmr_secreto:
                print('Parabens você acertou!')
                acertos.append(f'Número correto - Acertou na {chance}° tentativa.')
                break
            elif chance == 0:
                print('Chances esgotadas...')
                break
            elif tentativa > nmr_secreto:
                print('Tentativa maior que o correto. Tente novamente')
                chance -= 1
            else:
                print('Tentativa menor que o correto. Tente novamente.')
                chance -= 1
    except ValueError:
        print('Informação inválida. Digite apenas números!')

def sistema():
    while True:
        menu()
        acao = input('Digite a função que deseja realizar: ')

        if acao == '1':
            jogar()
        elif acao == '2':
            print(acertos)
        elif acao == '3':
            print('Saindo do sistema...')
            break

sistema()