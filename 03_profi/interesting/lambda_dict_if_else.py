def likes(names):
    response = {
        0: lambda: 'Никто не оценил данную запись',
        1: lambda: f'{names[0]} оценил(а) данную запись',
        2: lambda: f'{names[0]} и {names[1]} оценили данную запись',
        3: lambda: f'{names[0]}, {names[1]} и {names[2]} оценили данную запись',
        4: lambda: f'{names[0]}, {names[1]} и {len(names) - 2} других оценили данную запись',
    }
    return response[min(len(names), 4)]()
