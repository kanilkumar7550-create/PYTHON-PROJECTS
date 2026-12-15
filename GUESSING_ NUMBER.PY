# number Guessing Game
import random 
secret =random.randint(1,20)
attempts=0

while True:
    try:
        guess=int(input("Guess (1-20):"))
    except:
        print("Please enter a valid number")
        continue

    attempts=attempts+1

    if guess == secret:
        print("Correct! Attempts:",attempts)
        break
    elif guess > secret:
        print("Too high")
    else:
        print("Too low")
