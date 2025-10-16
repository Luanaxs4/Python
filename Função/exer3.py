'''Crie uma função verificar_idade(idade), que recebe a idade de uma pessoa e
retorna se ela é menor de idade ("Menor de idade"), adulta ("Adulto") ou idosa
("Idoso", se idade for 60 ou mais).'''

def verificar_idade(idade):
    if idade<18:
        return "Menor de idade"
    elif idade>=18 and idade<60:
        return "Adulto"
    else:
        return "Idoso"

idade = int(input('Idade:'))
print(verificar_idade(idade))
