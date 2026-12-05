# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 16: Revisao Integrada - Prova do 2 Bimestre
# ==============================================================================

'''
Você deve desenvolver o módulo de cálculo de área de rótulos para uma fábrica de embalagens metálicas cilíndricas.

Crie uma função chamada 'calcular_rotulo' que receba dois parâmetros:
o raio da base da lata em centímetros ('raio') e a altura da lata em centímetros ('altura').

Dentro da função:
1. Calcule a área lateral do cilindro utilizando a fórmula:
   area_lateral = 2 * math.pi * raio * altura
2. Sabendo que cada folha padrão de impressão cobre exatamente 150 cm²,
   utilize a função math.ceil() para determinar quantas folhas inteiras
   são necessárias para imprimir uma unidade desse rótulo.
3. Armazene a quantidade de folhas em uma variável local ('folhas') e
   retorne-a em um único ponto de saída com 'return'.

No programa principal, solicite o raio e a altura da lata ao usuário, chame a função 'calcular_rotulo' e exiba na tela a quantidade mínima de folhas necessárias.
'''

import math

def calcular_rotulo(raio, altura):
    area_lateral = 2 * math.pi * raio * altura
    folhas = math.ceil(area_lateral / 150)
    return folhas

print('--- Cálculo de Rótulo ---\n')

raio = float(input('Digite o raio da embalagem em cm: '))
altura = float(input('Digite a altura da embalagem em cm: '))
folhas = calcular_rotulo(raio, altura)

print(f"A quantidade mínima de folhas necessárias é: {folhas} folhas")