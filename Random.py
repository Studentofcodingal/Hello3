import random 
import time
playing = True
number = 23
print("I will generate a number")
time.sleep(0.75)
print("from 1 - 100")
time.sleep(0.75)
print("And you have to guess the ")
time.sleep(0.75)
print("number one digit at")
time.sleep(0.75)
print("a time.")
time.sleep(0.75)
print("The game ends when")
time.sleep(0.75)
print("you get 1 hero!")
while playing:
    guess = int(input("Gimme your best guess between 1, 100 : "))
    if number == guess:
        print("You win....")
        time.sleep(0.75)
        print(f"The number was {number}")
    else:
        print("Yeah, u are stupidly wrong")