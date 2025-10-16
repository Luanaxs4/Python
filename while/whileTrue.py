soma = 0
qtde = 0
while True:
    n = int(input(f'Entre com o num {qtde+1}:'))
    if n == -1:
        break
    else:
        soma += n
        qtde += 1
if soma != 0:
    print(f'Soma  = {soma}\nQtde = {qtde} números')

    
