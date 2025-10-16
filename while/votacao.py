dacena, guilherme, pablo, ricardo, tabata, nulo, branco, cont = 0,0,0,0,0,0,0,0
print('1 – DACENA\n2 – GUILHERME BOLHAS\n3 – PABLO MARCADO\n4 – RICARDO ANTIGO\n5 – TABATA CHATRAL\n6 - NULO\n7 - BRANCO')
while True:
    voto = int(input(f'Voto {cont+1} ='))
    cont +=1
    if voto == 0:
        break
    elif voto == 1:
        dacena +=1
    elif voto == 2:
        guilherme +=1
    elif voto == 3:
        pablo +=1
    elif voto == 4:
        ricardo +=1
    elif voto == 5:
        tabata +=1
    elif voto == 6:
        nulo +=1
    elif voto == 7:
        branco +=1
print('VOTAÇÃO ENCERRADA!!!')
print('Total de votos')
print(f'DACENA = {dacena}\nGUILHERME BOLHAS = {guilherme}\nPABLO MARCADO = {pablo}\nRICARDO MARCADO = {ricardo}\nTABATA CHATRAL = {tabata}\nNULO = {nulo}\nBRANCO = {branco}')
