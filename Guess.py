import random 
jacpot = random.randint(1,100)


Guess =  int(input("Guess the number" ))

while Guess != jacpot:
    if Guess < jacpot:
        print("Guess higher")
    else:
        print("Guess Lower")    
    
    Guess =  int(input("Guess the number"))


print("Correct answer")    