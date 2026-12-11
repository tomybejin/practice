import random

secret = random.randint(1, 10)
guess = int(input("Guess a number from 1 to 10: "))
tries = 1

while guess != secret:
	if guess < secret:
		print("Too low!")
	else:
		print("Too high!")
	guess = int(input("Guess again: "))
	tries = tries + 1

print(f"Correct! The number was {secret}. You needed {tries} tries.")
