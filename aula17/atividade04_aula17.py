# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 17: Listas e Manipulacao de Sequencias de Dados
# ==============================================================================

matriz_quadrada = [
    [10, 2,  5],
    [4,  15, 8],
    [7,  3,  20]
]

soma_diagonal_principal = 0

# Laços aninhados para percorrer as posições da matriz
for i in range(len(matriz_quadrada)):
    for j in range(len(matriz_quadrada[i])):
        # Verificação da condição de pertencimento à diagonal principal
        if i == j:
            soma_diagonal_principal += matriz_quadrada[i][j]

print("Matriz informada:")
for linha in matriz_quadrada:
    print(linha)

print(f"\nSoma dos elementos da diagonal principal: {soma_diagonal_principal}")
