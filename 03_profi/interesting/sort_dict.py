import csv


with open('data.csv', encoding='utf-8') as file:
    reader = csv.reader(file)
    result = {}
    for row in reader:
        email = row[-1]
        if '@' not in email:
            continue
        domain = email.split('@')[-1]
        result[domain] = result.get(domain, 0) + 1


with open('domain_usage.csv', 'wt',encoding='utf-8') as file:
    collumns = ['domain', 'count']
    sorted_rows = sorted(result.items(), key=lambda x: (x[1], x[0]))
    writer = csv.writer(file)
    writer.writerow(collumns)
    for row in sorted_rows:
        writer.writerow(row)
