import csv


def func_key(grade):
    number, letter = grade.split('-')
    return int(number), letter


with open('student_counts.csv', 'rt', encoding='utf-8') as file:
    reader = csv.DictReader(file, delimiter=',')
    year, *tail = reader.fieldnames
    columns = [year] + sorted(tail, key=func_key)
    rows = list(reader)

# DictWriter записывает в порядке столбцов, а не в порядке словаря.
with open('sorted_student_counts.csv', 'wt', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=columns, delimiter=',')
    writer.writeheader()
    writer.writerows(rows)
