import csv


def condense_csv(filename, id_name):
    with open(filename, 'rt', encoding='utf-8') as file:
        reader = csv.reader(file, delimiter=',')
        objects = {}
        for obj, attr, value in reader:
            if obj not in objects:
                objects[obj] = {id_name: obj}
            objects[obj][attr] = value
    output_filename = 'condensed.csv'
    with open(output_filename, 'wt', encoding='utf-8') as file:
        writer = csv.DictWriter(file, delimiter=',', fieldnames=objects[obj])
        writer.writeheader()
        writer.writerows(objects.values())
