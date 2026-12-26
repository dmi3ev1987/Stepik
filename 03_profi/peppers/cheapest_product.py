import csv


with open('prices.csv', 'rt', encoding='utf-8') as file:
    reader = csv.DictReader(file, delimiter=';')
    shop_prices = {}
    min_price = float('inf')
    for row in reader:
        shop, *prices = row.items()
        for price in prices:
            product, current_price = price
            min_price = min(min_price, int(current_price))
            shop_prices.setdefault(current_price, []).append(
                {product: shop[-1]}
            )

    min_price_product = min(
        shop_prices[str(min_price)], key=lambda d: list(d.items())[0]
    )
    min_product, min_shop = list(min_price_product.items())[0]
    print(min_product, min_shop, sep=': ')
