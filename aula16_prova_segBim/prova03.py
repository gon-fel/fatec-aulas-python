# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 16: Revisao Integrada - Prova do 2 Bimestre
# ==============================================================================

'''
Você deve desenvolver um simulador interativo de consumo elétrico residencial. Crie uma função chamada 'calcular_custo_aparelho' que receba três parâmetros: a potência do aparelho em Watts ('potencia_w'),
as horas de uso diário ('horas_dia') e a quantidade de dias de uso no mês ('dias_mes').

Dentro da função:
1. Calcule o consumo mensal em kWh:
   consumo_kwh = (potencia_w * horas_dia * dias_mes) / 1000
2. Multiplique o consumo pela tarifa fixa de R$ 0,85 por kWh, arredonde o valor final para 2 casas decimais com round() e retorne esse valor em um único ponto de saída.

No programa principal:
1. Crie um menu controlado por um laço 'while' com as opções:
   [1] Adicionar aparelho ao cálculo
   [2] Finalizar e exibir fatura total
2. Enquanto você não escolher "2", solicite potência, horas diárias e dias de uso, chame a função 'calcular_custo_aparelho' e acumule o custo retornado no valor total da residência.
3. Ao escolher "2", encerre o laço e exiba o custo mensal total acumulado formatado com duas casas decimais.
'''

def calcular_custo_aparelho(potencia_w, horas_dia, dias_mes):
    consumo_kwh = (potencia_w * horas_dia * dias_mes) / 1000
    custo = round(consumo_kwh * 0.85, 2)
    return custo

print('--- Simulador de Consumo Elétrico Residencial ---\n')
print('--- Menu ---')
print('[1] Adicionar aparelho ao cálculo')
print('[2] Finalizar e exibir fatura total')

menu = int(input('Escolha uma opção: '))

custo_total = 0

while menu != 2:
    if menu == 1:
        potencia = float(input('Informe a potência do aparelho (W): '))
        horas_dia = float(input('Informe as horas de uso diário: '))
        dias_mes = int(input('Informe a quantidade de dias utilizados no mês: '))

        custo_total += calcular_custo_aparelho(potencia, horas_dia, dias_mes)

    else:
        print('Opção inválida. Tente novamente.')

    print('\n--- Menu ---')
    print('[1] Adicionar aparelho ao cálculo')
    print('[2] Finalizar e exibir fatura total')
    
    menu = int(input('Escolha uma opção: '))

print(f'Custo mensal total: R$ {custo_total:.2f}')