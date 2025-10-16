'''A aposentadoria é um direito concedido a todos os contribuintes do INSS, desde que
cumpram alguns requisitos impostos pela legislação, que variam de acordo com o tipo de
aposentadoria escolhido pelo segurado. Os requisitos envolvem a idade e o tempo de
serviço do trabalhador. As condições para aposentadoria são:

- Ter pelo menos 65 anos,

- Ou ter trabalhado pelo menos 30 anos,

- Ou ter pelo menos 60 anos e ter trabalhado pelo menos 25 anos.

Faça um programa em Python que receba as informações necessárias para, após
analisar as condições acima, apresente a informação se o trabalhador está apto para se
aposentar ou não.'''

idade = int(input('Sua idade:'))
tempo = float(input('Anos de serviço trabalhados:'))
if tempo>idade:
    print('Idade menor que tempo trabalhado.')
else:
    if idade>= 65:
        print('Apto a aposentar!')
    elif idade>=60 and tempo>=25:
        print('Apto a aposentar!!')
    elif tempo>=30:
        print('Apto a aposentar!!!')
    else:
        print('Não está apto a aposentadoria.')
