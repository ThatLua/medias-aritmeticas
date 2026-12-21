soma = 0
nota = 1

total = int(input('Quantas provas você quer calcular?'))
pos = ['primeira', 'segunda', 'terceira', 'quarta', 'quinta', 'sexta', 'sétima', 'oitava', 'nona', 'décima', 'próxima']
x = 0

while (nota <= total):
  n = float(input(f'Qual a sua {pos[x]} nota?'))
  soma = soma + n
  nota = nota +1
  x = x + 1
  if x > 10:
    x = 10
  
media = soma/total
print('Sua média é:', media)