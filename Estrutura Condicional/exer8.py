idade = int(input('Entre com a idade:'))
if(idade <5):
    print('Idade não permitida!')
elif idade<=7:
    print('Infantil A')
elif idade>=8 and idade<=10:
    print('Infantil B')
elif idade>=11 and idade<=13:
    print('Juvenil A')
elif idade>=14 and idade<=17:
    print('Juvenil B')
else:
    print('Sênior')
    
