# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 17: Listas e Manipulacao de Sequencias de Dados
# ==============================================================================

def analisar_desempenho(notas):

    # Verificação de segurança para evitar divisão por zero em listas vazias
    if not notas:
        return 0, 0.0

    # Cálculo do somatório e da média aritmética
    soma_total = sum(notas)
    media_turma = soma_total / len(notas)
    
    # Contagem de notas superiores à média calculada
    acima_da_media = 0
    for nota in notas:
        if nota > media_turma:
            acima_da_media += 1
            
    return acima_da_media, media_turma


# Bloco principal para teste da função
vetor_notas = [7.5, 4.0, 9.2, 6.0, 8.5, 5.5, 10.0]
quantidade, media = analisar_desempenho(vetor_notas) # A função "analisar_desempenho" retorna dois valores: acima_da_media e media_turma. Quando chamamos a função, podemos capturar esses dois valores em variáveis separadas, aqui usei "quantidade" para acima_da_media e "media" para media_turma. Isso é possível porque uma função em Python pode retornar múltiplos valores como uma tupla, e podemos desempacotar essa tupla em variáveis diferentes.

print("\n --- Resultados da Análise de Desempenho ---")
print(f"Média geral da turma: {media:.2f}")
print(f"Alunos com nota acima da média: {quantidade}")