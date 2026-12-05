# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 17: Listas e Manipulacao de Sequencias de Dados
# ==============================================================================

'''Proposta: O sistema de gestão financeira de uma microempresa precisa de um módulo para consolidação do fluxo de caixa semanal.

Requisitos Funcionais:

 - Solicitar ao operador o registro de 7 lançamentos diários (valores positivos para receitas, valores negativos para despesas) em um vetor.
 - Calcular e exibir o saldo final acumulado no período.
 - Identificar e exibir o índice do dia e o valor referente ao maior gasto (maior valor negativo) registrado.
'''

lancamentos = []

for i in range(1, 7 + 1):
    lancamento = float(input(f"Informe o lançamento do dia {i}: R$"))
    lancamentos.append(lancamento)

saldo_final = sum(lancamentos)
print(f'Saldo Final Acumulado: {saldo_final:.2f}')

maior_gasto = min(lancamentos)
indice_maior_gasto = lancamentos.index(maior_gasto)
print(f'Maior Gasto: Dia {indice_maior_gasto + 1} - Valor: R$ {maior_gasto:.2f}')