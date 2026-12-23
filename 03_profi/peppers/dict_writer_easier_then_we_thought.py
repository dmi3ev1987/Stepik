import csv


def condense_csv(filename, id_name):
    with open(filename, 'rt', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        result = {}
        for row in reader:
            first_col, prop, value = row
            result.setdefault(first_col, []).append((prop, value))
    data = []
    columns = [id_name]
    for key, values in result.items():
        current_row = {id_name: key}
        for value in values:
            prop, val = value
            current_row[prop] = val
            if prop not in columns:
                columns.append(prop)
        data.append(current_row)
    output_filename = 'condensed.csv'
    with open(output_filename, 'wt', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=columns, delimiter=',')
        writer.writeheader()
        writer.writerows(data)


# TEST_3:

text = '''01,Artist,Otis Taylor
01,Title,Ran So Hard the Sun Went Down
01,Time,3:52
02,Artist,Waylon Jennings
02,Title,Honky Tonk Heroes (Like Me)
02,Time,3:29
03,Artist,David Allan Coe
03,Title,Willie Waylon And Me
03,Time,3:26'''

with open('data.csv', 'w', encoding='utf-8') as file:
    file.write(text)
condense_csv('data.csv', id_name='Position')

with open('condensed.csv', encoding='utf-8') as file:
    print(file.read().strip())
