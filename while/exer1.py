n1 = int(input('entre com o numero 1:'))
n2 = int(input('entre com o numero 2:'))
cont = 0
while cont<5:
    cont = int(input('Menu de Opções:\n1 – Somar\n2 – Subtrair\n3 – Multiplicar\n4 – Dividir\n5 – Sair\n'))
    if cont == 5:
        print('Finalizado!')
    else:
        if cont == 1:
            resul = n1 + n2
            print(f'Soma = {resul}')
        elif cont == 2:
            resul = n1 - n2
            print(f'Subtração = {resul}')
        elif cont == 3:
            resul = n1*n2
            print(f'Multiplicação = {resul}')
        elif cont == 4:
            if n2==0:
                print('Não é possivel dividir por zero!')
            else:
                resul = n1/n2
                print(f'Divisão = {resul}')
        else:
            print('Opção invalida!')
            cont = 0

        
