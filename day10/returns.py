def line_total(price, quantity):
    return price * quantity
def show_total(price, quantity):
    print(price * quantity)

total = line_total(12, 3)
print(total)
print(line_total(20, 2) + line_total(5, 4))

result = show_total(12, 3)
print(result)
