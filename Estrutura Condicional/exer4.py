'''Faça um programa em Python para calcular e mostrar o
peso ideal de uma pessoa,utilizando as seguintes fórmulas (onde h corresponde à altura):'''
# .lower() -> converter a string para minuscula e .upper() para maiuscula

sexo = input('Sexo (feminino ou masculino):').lower()
h = float(input('Sua Altura:'))
if sexo == 'feminino':
    ideal = 62.1*h
    print(f'Seu peso ideal é {ideal}')
else:
    if sexo == 'masculino':
        ideal = 72.7*h
        print(f'Seu peso ideal é {ideal}')

        
    
