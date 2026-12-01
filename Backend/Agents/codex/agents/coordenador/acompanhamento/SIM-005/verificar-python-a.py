import sys

valores = [2, 5, 8]
fator = 3
gerador = (n * fator for n in valores)
primeiro = next(gerador)
fator = 4
restante = list(gerador)
print(primeiro, restante, list(gerador))
print('Ambiente: CPython ' + sys.version.split()[0])
