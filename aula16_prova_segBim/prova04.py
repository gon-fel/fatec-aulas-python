# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 16: Revisao Integrada - Prova do 2 Bimestre
# ==============================================================================

'''
Você está programando o sistema de alerta de colisão de um veículo autônomo. Crie uma função chamada 'avaliar_obstaculo' que receba dois parâmetros numéricos: as coordenadas relativas 'x' e 'y' (em metros) de um objeto detectado à frente do veículo.

Dentro da função:
1. Calcule a distância direta (euclidiana) até o obstáculo utilizando a
   função math.hypot(x, y).
2. Utilize uma estrutura condicional (if-elif-else) para definir o nível de alerta em uma variável local ('status'):
   - Distância menor que 2.0 metros: "PERIGO: Frenagem de emergência"
   - Distância de 2.0 até 5.0 metros: "ATENÇÃO: Reduzir velocidade"
   - Distância maior que 5.0 metros: "SEGURO: Via livre"
3. Retorne o texto armazenado em 'status' em um único ponto de saída.

No programa principal, leia as coordenadas x e y, chame a função e exiba o status retornado na tela.
'''

import math

def avaliar_obstaculo(x, y):
    distancia = math.hypot(x, y)

    if distancia < 2.0:
        status = 'PERIGO: Frenagem de emergência'
    elif distancia <= 5.0:
        status = 'ATENÇÃO: Reduzir velocidade'
    else:
        status = 'SEGURO: Via livre'

    return status

print('--- Sistema de Alerta de Colisão ---\n')
x = float(input('Digite a coordenada x: '))
y = float(input('Digite a coordenada y: '))

status = avaliar_obstaculo(x, y)
print(f'\n--- ALERTA ---\n{status}')
