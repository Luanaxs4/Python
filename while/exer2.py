cont = 0
soma = 0
qtde = 0
while cont != -1:
    n = int(input(f'Entre com o num {qtde+1}:'))
    if n == -1:
        cont = -1
    else:
        soma += n
        qtde += 1
if soma != 0:
    print(f'Soma  = {soma}\nQtde = {qtde} números')

    
