# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 14: Definicao e Chamada de Funcoes
# ==============================================================================

def encontrar_maior(a, b): 
    if a > b:
        resultado = a
    else:
        resultado = b

    return resultado

num1 = float(input("\nDigite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

maior = encontrar_maior(num1, num2)

print(f"\nO maior número digitado foi: {maior}")

