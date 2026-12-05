# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 17: Listas e Manipulacao de Sequencias de Dados
# ==============================================================================

temperaturas = []

# Laço for para capturar 5 leituras de temperatura do usuário
for i in range(5):
    # Solicitação e conversão do dado de entrada para valor de ponto flutuante
    valor = float(input(f"Digite a temperatura da leitura {i + 1}: "))
    # Inserção do valor capturado ao final da lista
    temperaturas.append(valor) #.append adiciona o valor ao final da lista

print("\n--- Relatório de Temperaturas Registradas ---")

# Percurso da lista utilizando a extensão total via len() e range()
for indice in range(len(temperaturas)): 
    # Acesso direto e exibição do índice e valor armazenado
    print(f"Leitura no índice [{indice}]: {temperaturas[indice]} °C")
