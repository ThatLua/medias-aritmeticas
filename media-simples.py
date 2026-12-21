soma = 0
prova = 1

total = int(input('Quantas provas você quer calcular? '))

while (prova <= total):
  n = float(input(f'Qual a sua {prova}ª nota? '))
  soma = soma + n
  prova = prova +1
  
media = soma/total
print('Sua média é:', media)
