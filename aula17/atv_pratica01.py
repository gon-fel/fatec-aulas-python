# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 17: Listas e Manipulacao de Sequencias de Dados
# ==============================================================================

'''Proposta: A coordenação de um evento necessita de um programa para controlar a ocupação das cadeiras de uma sala VIP organizada em 4 fileiras com 4 assentos cada.

Requisitos Funcionais:

 - Inicializar uma matriz 4x4 preenchida com a letra 'L' (Livre).
 - Permitir que o operador informe a linha (0 a 3) e a coluna (0 a 3) para realizar a reserva de uma cadeira, alterando seu estado para 'O' (Ocupado).
 - Exibir o mapa atualizado da sala no terminal após cada alteração, interrompendo a execução apenas quando o usuário informar um índice inválido ou declarar encerramento.
'''
l = "L"
mapa_lugar = [
    [l, l, l, l],
    [l, l, l, l],
    [l, l, l, l],
    [l, l, l, l]

]
print('--- Mapa Atual dos Assentos ---')
for i in range(4):
    for j in range(4):
        print(f'{mapa_lugar[i][j]}', end='\t')
    print()

linha = int(input("\nInforme a fileira do assento (0-3): "))
coluna = int(input("Informe a coluna do assento (0-3): "))

mapa_lugar[linha][coluna] = 'O'

print('\n--- Mapa Atual dos Assentos ---')
for i in range(4):
    for j in range(4):
        print(f'{mapa_lugar[i][j]}', end='\t')
    print()