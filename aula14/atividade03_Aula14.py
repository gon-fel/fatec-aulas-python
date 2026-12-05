# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 14: Definicao e Chamada de Funcoes
# ==============================================================================

def converter_para_dolar (valor_real, cotacao_dolar):
    
    valor_dolares = valor_real / cotacao_dolar
    return valor_dolares

def converter_euro (valor_real, cotacao_euro):
    
    valor_euro = valor_real / cotacao_euro
    return valor_euro

reais = float(input("Digite o valor em reais: R$"))
cot_dolar = float(input("Digite a cotação atual do dolar (R$): "))
cot_euro = float(input("Digite a cotação atual do euro (R$): "))

dolares = converter_para_dolar(reais, cot_dolar)
euros = converter_euro(reais, cot_euro)

print("\n--- RESULTADO DA CONVERSÃO ---")
print(f"Valor em Dolares: US$ {dolares:.2f}")
print(f"Valo em Euros € {euros:.2f}")