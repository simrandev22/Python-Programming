import random 

target=random.randint(1,10) 

guess=0 #4

while guess != target:
    guess=int(input("Enter your guess (1-10) : ")) 
    if guess < target:
        print("too low")
        
    elif guess > target:
        print("too high")
    
else:
    print(f"Correct ! the number is {target}")