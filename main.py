import os
import random

""" Jogo pedra papel e tesoura"""
# pontuações
eu = 0
computador =0
objetos = ['pedra','papel','tesoura']

def quem_ganhou(lista):
    global eu, computador

    jogador = lista[0]
    computador_idx = lista[1]

    print(f'Jogador: {objetos[jogador]}\nComputador: {objetos[computador_idx]}')

    if jogador == computador_idx:
        print('Empate!')
    elif (jogador - computador_idx) % 3 == 1:
        print('Jogador Wins!')
        eu += 1
    else:
        print('Computador Wins!')
        computador += 1

def jogar():
    lista_jogadas = []
    while True:
        os.system('cls')
        print('='*41)
        print('BEM-VINDO AO JOGO PEDRA, PAPEL OU TESOURA')
        print('='*41)
        print(f'PLACAR:\nEu: {eu}\nComputador:{computador}')
        print('='*41)
        print('\nEscolha sua jogada:')
        print(' | '.join(f'{i} - {ob}' for i, ob in enumerate(objetos)))
            # escolha do jogador
        while True:
            try:
                op_jogador = int(input())
                if 0 <= op_jogador <= 2:
                    break
                print("Digite 0, 1 ou 2!")
            except ValueError:
                print("Apenas números!")
        computador_escolha = random.randint(0,2)
        lista_jogadas.append(op_jogador)
        lista_jogadas.append(computador_escolha)
        return lista_jogadas

while True:
    resultado = jogar()
    quem_ganhou(resultado)
    continuar = input("Jogar novamente? (s/n): ")
    if continuar.lower() != 's':
        break