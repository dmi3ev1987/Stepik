import sys


numbers = [int(line) for line in sys.stdin]

step_1, step_2 = numbers[1] - numbers[0], numbers[2] - numbers[1]
div_1, div_2 = numbers[1] / numbers[0], numbers[2] / numbers[1]

flag = False

if step_1 == step_2:
    current = numbers[0]
    for number in numbers[1:]:
        current += step_1
        if number != current:
            break
    else:
        flag = True
        print('Арифметическая прогрессия')
if div_1 == div_2:
    current = numbers[0]
    for number in numbers[1:]:
        current *= div_1
        if number != current:
            break
    else:
        flag = True
        print('Геометрическая прогрессия')

if not flag:
    print('Не прогрессия')
