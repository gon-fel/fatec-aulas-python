# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 16: Revisao Integrada - Prova do 2 Bimestre
# ==============================================================================

'''
Você deve implementar o sistema de controle de qualidade de uma linha de montagem de eixos mecânicos. O diâmetro nominal ideal de cada eixo é de 50.0 mm.

Primeiro, crie uma função chamada 'auditar_peca' que receba o diâmetro medido de uma peça ('diametro_mm'). Dentro da função, calcule o erro absoluto em relação ao padrão utilizando a função nativa abs(): erro = abs(diametro_mm - 50.0)

Utilizando if-elif-else, classifique a peça na variável 'parecer':
- erro <= 0.2 mm: "Aprovada"
- 0.2 < erro <= 0.8 mm: "Retrabalho"
- erro > 0.8 mm: "Descarte"
Retorne 'parecer' em um único ponto de saída.

No programa principal:
1. Solicite a quantidade total de peças que serão inspecionadas no lote.
2. Utilize um laço 'for' para ler o diâmetro de cada peça, chamar a função 'auditar_peca' e contabilizar separadamente quantas peças foram aprovadas, quantas vão para retrabalho e quantas foram descartadas.
3. Ao término do laço, exiba o resumo quantitativo do lote.
'''

def auditar_peca (diametro_mm):
    erro = abs(diametro_mm - 50.0)

    if erro <= 0.2:
        parecer = 'Aprovada'
    elif erro <= 0.8:
        parecer = 'Retrabalho'
    else:
        parecer = 'Descarte'

    return parecer

print('--- Controle de Qualidade de Eixos Mecânicos ---\n')

total_pecas = int(input('Digite a quantidade total de peças no lote: '))

aprovados = 0
retrabalho = 0
descarte = 0

for i in range(1, total_pecas + 1):
    diametro = float(input(f'Digite o diâmetro da peça {i}: '))
    parecer = auditar_peca(diametro)

    if parecer == 'Aprovada':
        aprovados += 1
    elif parecer == 'Retrabalho':
        retrabalho += 1
    else:
        descarte += 1

print('\n--- Resumo do Lote ---')
print(f'Aprovadas: {aprovados}')
print(f'Retrabalho: {retrabalho}')
print(f'Descarte: {descarte}')
