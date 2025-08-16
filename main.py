'''

so basically, this program will;
◉ generate a random number (within a list of numbers)
◉ check if it matches with the user inputted number
◉ output a statement giving feedback on the guess
+ check if the user input is within the range
+ goes on forever (starts a new game after each correct guess)

'''
import random
while True:
	lst = [0,1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
	# Generate a random number within the list
	random_number = random.choice(lst)
	while True:
	# Ask the user to input a number
		user_input = int(input(f"guess the number between {lst[0]} and {lst[-1]}: "))

		# Check if the user's input is within the valid range
		if user_input < lst[0] or user_input > lst[-1]:
			print(f"please enter a number between {lst[0]} and {lst[-1]}.")
			continue

		# Check if the user's input matches the random number
		if user_input == random_number:
			print("congrats! you guessed the correct number.")
			break
		elif user_input < random_number:
			print("your guess was too low. try again.")
		else:
			print("your guess was too high. try again.")
