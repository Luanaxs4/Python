"""Crie uma função calcular_media(nota1, nota2, nota3)que recebe três notas de
um aluno e retorna "Aprovado" se a média for maior ou igual a 7,
"Recuperação" se estiver entre 5 e 6.9, e "Reprovado" se for menor que 5."""

def calcular_media(nota1, nota2, nota3):
    media= (nota1+nota2+nota3)/3
    if media>=7:
        return "Aprovado"
    elif media>=5 and media<=6.9:
        return "Recuperação"
    else:
        return "Reprovado"


def notas():
    nota = float(input('nota:'))
    return nota

nota1 = notas()
nota2 = notas()
nota3 = notas()
print(calcular_media(nota1,nota2,nota3))
