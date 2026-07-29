# #product_prices = {
#     'laptop': 1200,
#     'mouse': 25,
#     'keyboard': 45,
#     'monitor': 300
# }
# Calculate the total price of all products

# Find the  heighest price?
"""
product_prices = {
    'laptop': 1200,
    'mouse': 25,
    'keyboard': 45,
    'monitor': 300
}

value=product_prices.values()
print(f"total price of all product is Rs.{sum(value)}")
print(f"highest price of given product is Rs.{max(value)}")

"""

# employee = {
#     'id': 'E1001',
#     'personal_info': {
#         'name': 'Alice',
#         'age': 28,
#         'emergency_contact': {
#             'name': 'Bob',
#             'relation': 'spouse'
#         }
#     },
#     'department': 'IT'
# }
# Add a new key 'phone' with value '9876543210' in personal_info

# Update the department from 'IT' to 'Engineering'

"""employee = {
    'id': 'E1001',
    'personal_info': {
        'name': 'Alice',
        'age': 28,
        'emergency_contact': {
            'name': 'Bob',
            'relation': 'spouse'
        }
    },
    'department': 'IT'
}

employee['personal_info']['phone']="9876543210"
print(employee)
"""


#type conversion : convert one data type to another data type

#implicit type conversion(data conversion): python interpreter automatically convert one data type another
#explicit type conersion(type casting)

# a=7.5
# b=2
# c=a+b
# print(c)


#type casting :python developer convert one data type to another 
# a=12
# b=12.5
# c=a+b
# c=int(a)
# print(c)

# a="12.12"
# b=float(a) #12.12
# b=int(b) #12
# print(b)
# print(type(b))

# a="sujan"
# b=list(a)
# print(b)


# a={
#     "name":"sujan",
#     "age":77
# }
# b=list(a.items())
# print(b)

# a=" python"
# print(list(a))

# op =['P','Y','T','H','O','N']

# a=[1,3,3,4,5,6,6]
# # b=[1,3,4,5,6]
# a=set(a)
# print(list(a))

"""a=[1,2,3,4,5]
b=[2,4,6,8]
# op=[2,4]

a=set(a) #{1,2,3,4,5}
b=set(b) #{2,4,6,8}

op=set(a).intersection(set(b)) #{2,4}
print(list(op)) #[2,4]
"""

# operator : it is symbol which is used to perform some operation between operand
# a+b=20
# a,b,20 -->operand
# +,= -->operator

# Arithmetic operator
"""a=5
b=3
print(a+b) #add
print(a-b) #substract
print(a*b) #multiply
print(a/b) #divide  2.5
print(a//b) #floor 2
print(a**b) #exponential a^b
print(a%b) #modulus
"""
#relational/comparison : ==,<,><=,>= ,>=,!=
# x=9
# y=9
# print(x!=y)

#Assignment operator : =,+=,-=
# a=40
# # a=a+2
# a*=2
# print(a)

#logical operator : and , or ,not
# a=20
# b=30

# print(a>b) #False
# print(a<b) #True

"""#and:  True and True =True 
print(a!=b and a<b)

#or -->atleast one should true 
print(a==b or a<b)

#not 
print(not a==b)"""

#membership operator : in ,not in
# a="hello sipalaya"
# print("hello"  in a)

# a=[1,2,3,4]
# print(4 in a)

#identiy operator : is , is not
"""a=[1,2,3]
b=[1,2,3]

print(id(a))
print(id(b))

# print(a is not b)

print(a is b) #True #memory address
print(a == b) #True (equalitor operator) #exact value

"""


# conditional statment :
#making decision based value of variable hold or result 
#if statement 
# if condition:
    #body of code

# age=90

# if age>40: #True
#     print("he is older then me")
#     print("hello world")
    
    
# print("hello world ,other imp code ")

# if else statement
# if condtion:
#     # code
# else:
#     #code

# age=12

# if age>18:
#     print("you can vote")
# else:
#     print("you cannot vote")

