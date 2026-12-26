import csv


with open('prices.csv', 'rt', encoding='utf-8') as file:
    reader = csv.DictReader(file, delimiter=';')
    min_price = None
    shop_field_name, *_ = reader.fieldnames
    for row in reader:
        shop = row[shop_field_name]
        for product, str_price in row.items():
            if product == shop_field_name:
                continue
            current_price = (int(str_price), product, shop)
            if min_price is None or current_price < min_price:
                min_price = current_price

price, product, shop = min_price
print(product, shop, sep=': ')
