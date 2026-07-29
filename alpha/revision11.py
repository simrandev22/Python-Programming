# #Task:
# # Write a Python program that accepts a string and counts the number of upper and lower case letters. 
# # Sample String : 'My Name is Sujan' 
# # Expected Output : No. of Upper case characters : 3 No. of Lower case Characters : 10




# data="my name is sujan"
# abc=0
# lower=0 #1

# for i in data:
#     if i.isupper():
#         # upper=upper+1
#         upper += 1
        
#     else:
#         lower+=1
    
# print(f"No. of Upper case characters :{upper}")
# print(f"No. of Lower case Characters :{lower}")

# name="sujan"
# age=77

# # print("my name is ",name,"my age is ",age)
# print(f"my name is {name} and age is {age}")


# Write a Python program that takes a string and returns a dictionary where:

# Keys are the unique characters in the string

# Values are the counts of each character

# input="aabbssssdka"
# expected Output
# {"a": 3, "b": 2, "s": 4, "d": 1, "k": 1}

# input="aabbssssdka"
# op={}

# # op={
# #     "a":2,
#     #   "b":2,
#     # "s":4
# # }

# for abc in input:
#     if abc in op:
#         op[abc] +=1
#     else:
#         op[abc]=1
        
# print(op)
        


# a={
#     "name":"sujan",
#     "age":88
# }

# print("sujan" in a)


# Task:
# Python program to check the validity of password input by users
# At least 8 characters long.
# Contains at least one uppercase letter.
# Contains at least one lowercase letter.
# Contains at least one digit.
# Contains at least one special character
# note: Clearly indicate which specific requirements were not met

"""password="Sujan710@"

length_ok=False
upper_ok=False
lower_ok=False
digit_ok=False
special_ok=False

if len(password)>=8:
    length_ok=True
    
for i in password:
    if i.isupper():
        upper_ok=True
        
    elif i.islower():
        lower_ok=True
        
    elif i.isdigit():
        digit_ok=True
        
    elif i in "!@#$%^&*<>":
        special_ok=True
        

if length_ok:
    print("password must be at least 8 character")
    
elif not lower_ok:
    print("password must contain at least one lower")
    
elif not upper_ok:
    print("password must contain at least one upper")
    
elif not  special_ok:
    print("password must contain at least one speacial charater")
    
else:
    print("valid password,you can register !!!")
    
    
    
        """
        
        
# while loop :run until some condition is true

# while condition: #true
    #code of body
    
# c=0 #initial point
# while c<5: #stop condition
#     print("hello sipalaya",c)
#     c+=1 #step
    
    
# for loop : 
# for keyword
# number of iteration already known
# range()
# #fast 



# while loop
# while keyword
# unknown
# #no range 
# speed is slow as compare to for loop


#while loop

# secret="sujan"
# guess='' #ram

# while secret!=guess:
#     guess=input("Enter your guess") 
    
# else :
#     print("your guess is correct")
    

    

    

    


