# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 7: Estruturas Condicionais (if-elif-else)
# ==============================================================================

# 1. Entrada de dados
idade = int(input("Digite a sua idade: "))

# 2. Estrutura Condicional para verificação de faixa etária
if idade > 18:
    classificacao = "Classificaço: Adulto"  

elif idade < 18 and idade > 12:
    classificacao = "Classificação: Adolescente"

else:
    classificacao = "Classificação: Criança"

# 3. Saída de Dados
print(classificacao)