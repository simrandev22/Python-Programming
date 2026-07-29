import random

a='welcome'
print(a.center(70,'+'))
var='''
      Remember :
      s for Scissor 
      p for papper
      r for rock
      
      Rules :
      S >> P , P >> R , R >> S 
      '''
print(var)
user=input("Enter you valid choice : \n") #r -->R
user=user.upper()

computer=random.choice(['S','P','R'])

print(f"Your choice is {user} and computer choice is {computer}")


if (user=="S" and computer=='P') or (user=='P' and computer=='R') or \
    (user=='R' and computer=='S'):
    print("you win !!!!")
    
elif user==computer:
    print("draw!!!")
    
elif user not in ['S','P',"R"]:
    print("Invalid Keyword , please Enter a valid keyword !!!")
    
else:
    print("computer win!!!")
    

  