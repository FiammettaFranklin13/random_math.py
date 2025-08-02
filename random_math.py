#.random.randint (number)
#random.random (float)
#random.choices (anything)
#1. Number guessing game
import random
secret = random.randint(1,5)
guess = int(input("Guess a number from 1-5"))
if secret == guess:
    print("You guessed correct")
else:
    print("Nice try, but you guessed wrong, the number was", secret)
#2.Create a program to play rock, paper, and scissors. Use a random module to select from the given options Check whether the random guess matches the user’s answer.
import random
options = ("rock","paper","scissors")
comp_options = random.choice (options)
player = input("Please enter either of the options: rock, paper, scissors:").lower()
print("computer chose", comp_options)
if player == comp_options:
    print("It's a tie!!")
elif player == "rock" and comp_options == "scissors" or player == "paper" and comp_options == "rock" or player == "scissors" and comp_options == "paper":
    print ("Yay you win!!!!")
else:
    print("Sorry you lose computer chose", comp_options)
#Write a program to understand the different functions of the math module.
import math
#square root 
square_root = int(input("You can enter the number you want to find the square root of:"))
print("The square root of",square_root,"is",math.sqrt(square_root))
#power
power1=int(input("Please enter the first number of the power calculation"))
power2 =int(input("Please enter the second number of the power calculation"))
#Activity number 3
print(math.pow(power1,power2))
print("📉 Floor of 7.8:", math.floor(7.8))

print("📈 Ceil of 7.2:", math.ceil(7.2))