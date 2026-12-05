# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 16: Revisao Integrada - Prova do 2 Bimestre
# ==============================================================================

'''
Construa um sistema de despacho de cargas de uma transportadora. O sistema exige duas funções personalizadas:

Função 1 — 'calcular_frete_entrega(distancia_km, peso_kg)':
- Calcula o custo base: R$ 40,00 fixos + (distancia_km * 1.15) + (peso_kg * 0.80).
- Aplica um adicional de risco com if-elif-else:
  * Se peso_kg > 500 kg: soma R$ 120,00 ao frete.
  * Senão, se distancia_km > 300 km: soma R$ 75,00 ao frete.
  * Senão: acréscimo R$ 0,00.
- Retorna o valor arredondado com round(valor, 2) em saída única.

Função 2 — 'calcular_custo_combustivel(distancia_km, preco_litro)':
- Sabendo que os caminhões da frota percorrem em média 3.8 km por litro de diesel, calcule os litros necessários arredondando sempre para cima com math.ceil(distancia_km / 3.8).
- Multiplique os litros inteiros pelo 'preco_litro' e retorne o custo
  arredondado com round() em saída única.

Programa Principal:
1. Utilize um laço 'while' externo para gerenciar o expediente através do menu:
   [1] Processar rota de caminhão
   [2] Encerrar expediente
2. Ao selecionar a opção "1":
   - Solicite o preço atual do litro do diesel e a quantidade de entregas que aquele caminhão fará na rota.
   - Execute um laço 'for' interno percorrendo cada entrega da rota:
     * Leia a distância (km) e o peso (kg) da entrega.
     * Chame as duas funções para obter a receita do frete e o gasto de combustível daquela entrega.
     * Acumule a receita total e o gasto total de combustível da rota.
   - Ao final do 'for', calcule o lucro líquido da rota (receita - combustível) e exiba o balanço financeiro daquela viagem.
3. Ao selecionar "2", encerre o 'while' exibindo o faturamento líquido
   acumulado de todos os caminhões processados no dia.
'''

import math

def calcular_frete_entrega(distancia_km, peso_kg):
    frete = 40 + (distancia_km * 1.15) + (peso_kg * 0.80)

    if peso_kg > 500:
        acrescimo = frete + 120
    elif distancia_km > 300:
        acrescimo = frete + 75
    else:
        acrescimo = frete

    return round(acrescimo, 2)

def calcular_custo_combustivel (distancia_km, preco_litro):
    litros_necessarios = math.ceil(distancia_km / 3.8)
    custo = litros_necessarios * preco_litro
    return round(custo, 2)

print('--- Sistema de Despacho de Cargas ---\n')
print('--- Menu ---')
print('[1] Processar rota de caminhão')
print('[2] Encerrar expediente')

menu = input('Escolha uma opção: ')

faturamento_liquido = 0

while menu != '2':
    if menu == '1':
        preco_litro = float(input('\nInforme o preço atual do litro do diesel: '))
        quantidade_entregas = int(input('Informe a quantidade de entregas para a rota: '))

        receita_total = 0
        gasto_total = 0

        for i in range(1, quantidade_entregas + 1):
            distancia_km = float(input(f'\nInforme a distância em km da entrega {i}: '))
            peso_kg = float(input(f'Informe  o peso em kg da entrega {i}: '))

            receita = calcular_frete_entrega(distancia_km, peso_kg)
            custo_combustivel = calcular_custo_combustivel(distancia_km, preco_litro)

            receita_total += receita
            gasto_total += custo_combustivel

        lucro_liquido = receita_total - gasto_total

        faturamento_liquido += lucro_liquido

        print('\n--- Balanço Financeiro da Rota ---')
        print(f'Receita Total: R${receita_total:.2f}')
        print(f'Gasto Total com Combustível: R${gasto_total:.2f}')
        print(f'Lucro Líquido: R${lucro_liquido:.2f}')

    else:
        print('Opção inválida. Tente novamente.\n')
    print('\n--- Menu ---')
    print('[1] Processar rota de caminhão')
    print('[2] Encerrar expediente')

    menu = input('Escolha uma opção: ')

print('\n--- Encerrando Expediente ---')
print(f'Faturamento líquido do dia: R${faturamento_liquido:.2f}')