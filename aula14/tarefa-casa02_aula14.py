# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 14: Definicao e Chamada de Funcoes
# ==============================================================================

import math

print("\n--- MENU ---")
print("[C] Calcular")
print("[S] Sair")

menu = input("Escolha uma opção: ").upper()

while menu != 'S':   
    
    if menu == 'C':    
        area = float(input("Informe a área da placa em m²: "))

        raio_area = area / math.pi
        raio = math.sqrt(raio_area)

        print(f"Raio: {raio:.2f}")
        
        if raio < 1:
            print("Pequeno")
        elif raio <= 3:
            print('Médio')
        else:
            print("Grande")

    else:
        print("Escolha inválida.")

    print("\n--- MENU ---")
    print("[C] Calcular")
    print("[S] Sair")

    menu = input("Escolha uma opção: ").upper()

print("Programa encerrado.")