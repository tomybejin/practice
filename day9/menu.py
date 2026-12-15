#!/usr/bin/env python3
prices = {"foam roller": 29.99, "massage ball": 12.5, "resistance band": 19.99, "yoga mat": 34.99}
for product, price in prices.items():
    print(f"{product}: ${price}")

print(f"{len(prices)} products")
