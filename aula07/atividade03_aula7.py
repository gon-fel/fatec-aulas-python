# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 7: Estruturas Condicionais (if-elif-else)
# ==============================================================================

salario = float(input("Informe o seu salário: R$"))

# 2. Estrutura Condicional para faixas de imposto de renda
if salario <= 2259.20:
    aliquota = "Situação: Isento de IRPF"
elif salario <= 2826.65:
    aliquota = "Alíquota aplicada: 7.5%"
elif salario <= 3751.05:
    aliquota = "Alíquota aplicada: 15.0%"
elif salario <= 4664.68:
    aliquota = "Alíquota aplicada: 22.5%"
else:
    aliquota = "Alíquota aplicada: 27.5%"

# 3. Saída de Dados
print(aliquota)