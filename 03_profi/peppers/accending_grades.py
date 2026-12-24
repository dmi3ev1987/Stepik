import csv


def sort_classes(current_class):
    number, letter = list(current_class)[0].split('-')
    return int(number), letter


with open('student_counts.csv', 'rt', encoding='utf-8') as file:
    columns, *rows = csv.reader(file, delimiter=',')
    year_key, *classes_key = columns
    result = {}
    for year, *classes in rows:
        sorted_class = sorted(
            [
                {cur_class: int(count)}
                for cur_class, count in zip(classes_key, classes)
            ],
            key=sort_classes,
        )
        row = {year_key: year}
        sorted_class
        for el in sorted_class:
            key, value = list(el.items())[0]
            row[key] = value
        result[year] = row

with open(
    'sorted_student_counts.csv', 'wt', encoding='utf-8', newline=''
) as file:
    writer = csv.DictWriter(file, fieldnames=result[year], delimiter=',')
    writer.writeheader()
    writer.writerows(result.values())
