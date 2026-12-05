# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 14: Definicao e Chamada de Funcoes
# ==============================================================================

def verificar_situacao (a, b, c):
    media = (a + b + c) / 3

    if media > 6:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

    return situacao


nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

resultado = verificar_situacao(nota1, nota2, nota3)

print(f"\nSituação final do aluno: {resultado}")
