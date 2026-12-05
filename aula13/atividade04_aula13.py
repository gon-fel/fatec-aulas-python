# ==============================================================================
# FATEC Taquaritinga - ADS | Lógica de Programação
# Aula 13: Estruturas de Repeticao (while)
# ==============================================================================

opcao = 0
soma_notas = 0
quantidade_notas = 0
escolha = ''

while opcao != 3:
    try:
        print('--- MENU DE NOTAS ---')
        print("[1] Digitar nota")
        print('[2] Média aritmética final')
        print('[3] Finalizar')
    
        opcao = int(input('\nEscolha uma opção: '))
        
        if opcao == 1:
            nota = float(input('Digite a nota (0 a 10): '))
            
            if 0 <= nota <=10:
                soma_notas += nota
                quantidade_notas += 1

            else:
                print('Nota Inválida.')

            escolha = input('Deseja digitar outra nota? (S/N): ').upper()
            
            if escolha == 'S':
                 while escolha == 'S':
                    nota = float(input('Digite a nota (0 a 10): '))
                    
                    if 0 <= nota <=10:
                        soma_notas += nota
                        quantidade_notas += 1
                        
                        escolha = input('Deseja digitar outra nota? (S/N): ').upper()
        elif opcao == 2:
                if quantidade_notas > 0:
                    media = soma_notas / quantidade_notas
                    print(f'A média aritmética final é: {media:.2f}')
                else:
                    print('Nenhuma nota foi registrada')
                
        elif opcao == 3:
            if quantidade_notas <=0:
                print('Nenhuma nota foi digitada.')        
                

    except ValueError:
        print('Opção inválida. Por favor, escolha uma opção válida.')

        continue

print('Programa encerrado.')