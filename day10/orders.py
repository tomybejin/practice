prices = {"foam roller": 30, "massage ball":12, "resistance band":20}

def get_price(product):
    if product in prices:
        return prices[product]
    else:
        return 0

def order_total(product, quantity):
    return get_price(product) * quantity

print(order_total("foam roller", 2))
print(order_total("massage ball", 3) + order_total("resistance band", 1))
print(order_total("yoga mat", 5))
