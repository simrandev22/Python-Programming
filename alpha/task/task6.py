# Write a Python program that accepts a string and counts the number of upper and lower case letters. 
# Sample String : 'My Name is Sujan' Expected Output : No. of Upper case characters : 3 No. of Lower 
# case Characters: 10

# solution:
"""upper=0
lower=0

input=input("Enter  your sentence : \n")

for i in input: #
    if i.isupper():
        upper+=1
    elif i.islower():
        lower+=1
        
        
print(f"No, of upper case character : {upper}")
print(f"No, of lower case character : {lower}")
"""
u=0
l=0
a="HELLOWorld"
for i in a:
    if i.isupper():
        u+=1
    elif i.islower():
        l+=1
        
print(u)
print(l)
        
        
        