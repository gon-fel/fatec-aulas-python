# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 17: Listas e Manipulacao de Sequencias de Dados
# ==============================================================================

grade_sensores = [
    [22.5, 23.0, 21.8],
    [24.1, 23.8, 25.0],
    [20.9, 21.5, 22.1]
]

print("--- Grade de Sensores Ambientais (Matriz 3x3) ---")

# Laço externo: itera sobre cada linha da matriz usando o índice i
for i in range(len(grade_sensores)):

    # Laço interno: itera sobre cada coluna da linha i usando o índice j
    for j in range(len(grade_sensores[i])):

        # Exibição do valor formatado com uma casa decimal
        print(f"{grade_sensores[i][j]:.1f}", end="\t") # O parâmetro end define o que será impresso ao final da linha, por padrão é "\n" (quebra de linha). Aqui usamos "\t" para adicionar uma tabulação em vez de quebrar a linha.

    # Quebra de linha ao final do processamento de cada linha da matriz
    print() 