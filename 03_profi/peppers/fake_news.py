from datetime import datetime, timedelta


def choose_plural(amount, declensions):
    number = amount % 100 if amount > 100 else amount
    number = number % 10 if number > 20 else number
    declension = ''
    if number == 1:
        declension = declensions[0]
    elif 2 <= number <= 4:
        declension = declensions[1]
    else:
        declension = declensions[2]
    return f'{amount} {declension}'


def fake_news(issue_date, input_date):
    td = issue_date - input_date
    total = td.total_seconds()
    if total <= 0:
        return 'Курс уже вышел!'
    days = int(total // 86400)
    total %= 86400
    hours = int(total // 3600)
    total %= 3600
    minutes = int(total // 60)
    
    days_declensions = ('день', 'дня', 'дней')
    hours_declensions = ('час', 'часа', 'часов')
    minutes_declensions = ('минута', 'минуты', 'минут')
    
    result = 'До выхода курса осталось: '
    
    if days > 0:
        result += choose_plural(days, days_declensions)
        if hours > 0:
            result += f' и {choose_plural(hours, hours_declensions)}'
    elif hours > 0:
        result += choose_plural(hours, hours_declensions)
        if minutes > 0:
            result += f' и {choose_plural(minutes, minutes_declensions)}'
    else:
        result += choose_plural(minutes, minutes_declensions)
    return result

pattern = '%d.%m.%Y %H:%M'
issue_date = datetime.strptime('08.11.2022 12:00', pattern)
input_date = datetime.strptime(input(), pattern)

print(fake_news(issue_date, input_date))
