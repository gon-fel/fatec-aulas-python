# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 12: Funcoes da Biblioteca math
# ==============================================================================

import math

# 1. Entrada dos Dados:
comprimento_escada = float(input("Informe o comprimento da escada em metros: "))
angulo_grau = float(input("Informe o angulo de inclinação da escada em relaçao ao chão em graus: "))

# 2. Processamento: 
angulo_rad = math.radians(angulo_grau)
distancia = comprimento_escada * math.cos(angulo_rad)

# 3. Saída: 
print('-' * 30)
print(f"A distância horizontal do pé da escada até a parede é de: {distancia:.2f} metros.\n") # esse \n é apenas para visualização ficar melhor no terminal.
