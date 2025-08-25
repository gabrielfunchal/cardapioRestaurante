#Tela inicial que irá aparecer para o usuário
print('Bem vindo a loja do Gabriel Funchal')
valorPedido = float(input('Qual o valor do pedido seu pedido: '))
qtParcela = int(input('Qual a quantidade de parcelas: '))

#Condicional conforme for o valor de parcelas selecionado, seguindo as parcelas e suas regras
if (qtParcela < 4):
    valorParcela = valorPedido / qtParcela
    totalParcelado = valorPedido
    print(f'O valor de parcelas é: {valorParcela:.2f} ')
    print(f'O valor total parcelado é: {totalParcelado:.2f}')
elif qtParcela >= 4 and qtParcela < 6:
    totalParcelado = valorPedido * 1.04
    valorParcela = totalParcelado / qtParcela
    print(f'O valor de parcelas é: {valorParcela:.2f} ')
    print(f'O valor total parcelado é: {totalParcelado:.2f}')
elif qtParcela >= 6 and qtParcela < 9:
    totalParcelado = valorPedido * 1.08
    valorParcela = totalParcelado / qtParcela
    print(f'O valor de parcelas é: {valorParcela:.2f} ')
    print(f'O valor total parcelado é: {totalParcelado:.2f}')
elif qtParcela >= 9 and qtParcela < 13:
    totalParcelado = valorPedido * 1.16
    valorParcela = totalParcelado / qtParcela
    print(f'O valor de parcelas é: {valorParcela:.2f} ')
    print(f'O valor total parcelado é: {totalParcelado:.2f}')
elif qtParcela >= 13:
    totalParcelado = valorPedido * 1.32
    valorParcela = totalParcelado / qtParcela
    print(f'O valor de parcelas é: {valorParcela:.2f} ')
    print(f'O valor total parcelado é: {totalParcelado:.2f}')

    
phyton -m venv .venv
.\.venv\Scripts\activate

pip install -U pip
