soma = 0
total = int(input('Quantas provas você quer calcular? '))

for i in range(1, total+1, 1):
  n = float(input(f'Qual a sua {i}ª nota? '))
  soma += n
  prova += 1
  
media = soma/total
print('Sua média é:', media)
