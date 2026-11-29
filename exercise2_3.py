age = float(input('Уведіть вік: '))
height = float(input('Уведіть зріст: '))
body = int(input('Уведіть значення для статури: '))

if age <= 40:
    weight = height - 110
else:
    weight = height - 100

if body == 1:
    weight = weight * 0.9
else:
    weight = weight * 1.1

print('Ідеальна маса: ', weight)
