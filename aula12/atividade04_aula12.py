# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 12: Funcoes da Biblioteca math
# ==============================================================================

nota1 = float(input("Informe a nota 1: "))
nota2 = float(input("Informe a nota 2: "))
nota3 = float(input("Informe a nota 3: "))

# 2. Processamento: 
media = (nota1 + nota2 + nota3) / 3

media_arredondada = round(media, 1)

# 3. Saída: 
print(f"A média final é: {media_arredondada}")

    
