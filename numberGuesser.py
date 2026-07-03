import random as rand

number = rand.randint(1,20)
print("I am thinking of a number between 1 and 20")

#Setup a loop for 6 turns 
#If else statement
for i in range(6):
    print("Take a guess.")
    guess = int(input(">"))
    if guess < number:
        print("Your Guess is too low.")
    elif guess > number:
        print("Your guess is too high.")
    else :
        break
if guess == number :
    print("Good job! You got it in " + str(i+1) + " guesses!" )
else:
    print("You lose! The number was " + str(number)+ "." )        