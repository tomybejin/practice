prices = {"foam roller": 29.99, "massage ball": 12.5, "resistance band": 19.99}

product = input("Which product? ").lower()

if product in prices:
	print(f"{product} costs ${prices[product]}")
else:
	print(f"Sorry, we don't sell {product}.")
