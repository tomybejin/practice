products = ["foam roller", "massage ball", "resistance band", "skipping rope"]

choice = input("Which product are you looking for? ").lower()
if choice in products:
	print(f"Yes, TBM sells {choice}.")
else:
	print(f"Sorry, TBM doesn't sell {choice}.")
print(f"TBM has {len(products)} products.")
