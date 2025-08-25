def welcome (s1):
    tam = len(s1)
    #Só imprime caso exista algum caractere
    if tam:
        print('-','-' * tam, '-')
        print('|', s1, '|')
        print('-','-' * tam, '-')
def exibir_cardapio():
    print("-" * 53)
    print("                  CARDAPIO            ")    
    print("-" * 53)
    print("| Tamanho | Bife Acebolado (BA) | Filé de Frango (FF) |")
    print("-" * 53)
    print("|    P    |      R$ 16.00       |       R$ 15.00      |")
    print("|    M    |      R$ 18.00       |       R$ 17.00      |")
    print("|    G    |      R$ 22.00       |       R$ 21.00      |")
    print("-" * 53)

welcome('Bem vindo - Restaurante - Gabriel Funchal')
#Exibe o cardapio conforme as opções do restaurante
exibir_cardapio()

total_pedido = 0

while True:
    sabor = input('Qual o sabor deseja (BA/FF): ').upper()
    #validação do sabor!
    if (sabor != 'BA' and sabor != 'FF'): 
        print('Sabor inválido. Tente novamente!')
        print('\n')
        continue
    
    tamanho = input('Digite o tamanho desejado (P/M/G): ').upper()
    #Validação do tamanho!
    if (tamanho not in ['P', 'M', 'G']): 
        print('Tamanho inválido inválido. Tente novamente!')
        print('\n')
        continue
    
    if (sabor == 'BA'):
        if (tamanho == 'P'):
            preco = 16
        elif (sabor == 'M'):
            preco = 18
        #Visto que a validação dos tamanhos acontece antes, aqui basta colocar um else, a única opção que restou é G
        else :
            preco = 22
    elif (sabor == 'FF'):
        if(tamanho == 'P'):
            preco = 15
        elif(tamanho == 'M'):
            preco = 17
        #Visto que a validação dos tamanhos acontece antes, aqui basta colocar um else, a única opção que restou é G
        else:
            preco = 21
            
    #Mostra o pedido:
    print(f'Você pediu {sabor} no tamanho {tamanho}. Valor: R$ {preco:.2f}')
    print('\n')
    
    #soma do total do pedido
    total_pedido += preco
    n1 = input('Deseja pedir mais alguma coisa? (S/N): ').upper()
    if n1 == 'N':
        break
#finalização do pedido
print(f'\nValor total do pedido: R$ {total_pedido:.2f}')
print('Obrigado pela preferência!!!!')
        
            
            
