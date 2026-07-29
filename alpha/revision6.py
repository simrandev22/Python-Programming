#dictionary :collection of data  items(data structure) that have key value pair,order(after 3.7 version ),mutable,donot allow duplicate value 

a={
    "name":"sujan",
    'age':88,
    'age':89
}


# print(a)
# print(len(a))

# print(a["nam"])
# print(a.get('name',"data is found"))
print(a.values())
print(a.keys())
print(a.items())


# var=dict(name="sujan",age=99)
# print(type(var))
# print(var)

# a={
#     "name":"sujan",
#     'age':88,
   
# }

a["email"]="ram@gmail.com"

a.update({
    "address":"pokhara",
    "email":"ram@gmail.com",
    "age":89
})
# print(a)
# a.clear()
# del a
# del a['age']
# a.pop("age")
# a.popitem()

# print(a)
# b=a #reference 


# a={
#     "name":"sujan",
#     'age':88,
#     "email":"sujan@gmail.com"
   
# }

# b=a.copy()
# a.setdefault("email","ram@gmail.com")
# print(a)

# a["email"]="sujan@gamil.com"
# print(a)
# print(b)

# a=[1,2,3,4]
# b=dict.fromkeys(a,"sujan")
# print(b)



# nested dictionary : one dictionary inside another dictionary
"""
emplyoee ={
    "name":"sujan",
    "department":{
        "name":"IT",
        "floor":"first floor"
    },
    "skill":["python","sql","restapi"]
}

# var=emplyoee["name"]

print(emplyoee["department"]['floor'])

print(emplyoee["skill"][0]) # ['python', 'sql', 'restapi']

"""

# Given the dictionary person = {'name': 'sujan', 'age': 23, 'city': 'Kathmandu'}, add a new key-value pair 'job': 'Developer' to the dictionary. 
# Then update the value of the 'name' key to 'Ram Bahadur' and 'age' to 29.

person = {
    'name': 'sujan', 
    'age': 23,
    'city': 'Kathmandu'
    
    }


# Given a dictionary:
my_details = {
    'name':'Sujan',
    'grade': 0,
    'address':'ktm',
    'hobbies':{
        'sports':'running',
        'game':'pubg',
        'novel':'xyz',
        'anime':'one piece',
    },
    'email':'sujan@gmail.com'
}


# print(my_details['email'])
# print(my_details['hobbies']['novel'])

my_details['name']="hari"

b={
    "novel":"harry potter"
}
my_details['hobbies']['novel']="harry potter"
print(my_details)



# Change the value of 'novel' key from 'xyz' to 'Harry Potter'


#  Write a Python program to sum all the values in a dictionary (suppose all the values are integer).

a={
    "math":int(input("enter your math marks : ")),
    "science":int(input("enter your science marks : ")),
    "social":int(input("enter your social marks : ")),
    "nepali":int(input("enter your nepali marks : "))
}

v=a.values() #[44,98,77,78]
total_marks=sum(v) #219
average=total_marks/len(a)
print(average)


