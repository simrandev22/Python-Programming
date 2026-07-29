#Task 2: Find Longest Word
# Description: Write a program that:

# Takes a sentence input from the user

# Finds and displays the longest word in it

# a=input("enter your sentence : ")
# b=a.split() #['my','name','is','sujan']
# print(max(b,key=len))



# Task:
# Write a Python program that takes a list of numbers and give the second largest number in the list
# input=[4,5,1,4,2,3,8,9,11,55,0,9]
# # output=11

# input=[66,61,4,5,1,4,2,3,8,9,55,0]
# input.sort(reverse=True)
# print(input[1])

# # print(input[8])


# Task:
"""Write a Python program that:

Takes a sentence as input from the user

Counts and displays the number of words in the sentence
input="my name is sujan"
output="total word in sentence is 4
"""
"""
input=input("Enter your sentence :")
a=input.split()#['my','name','is','sujan']
var=len(a) #4
print(f"total word in sentence is {var}")

"""

# immutable -->str,tuple,range
#mutable -->list 
# tuple =immutble,order
#primitive data type :set of basic data types form which all other new data type  are constructed
#int,float,booolean,str,none ,complex

#non primitive data type 
# list =["sujan",12,False] #group of multiple data
#tuple 
# dictionary,
# range,set
# a=12
# a=["sujan"]

# a={
#     "name":"sujan"
# }


#tuple : immutable ,order,duplicate value 
# a=("sujan","hari",12,3.33)
# print(type(a))
# print(a)
# # a[0]="ram"
# # print(a)
# print(a.index("sujan"))
# print(a.count("sujan"))


#different tuple & list
# list -->mutable [] -->list can dynamically grow or shrink-->more memory consume -->performance slow
#tuple -->immutable (),fixed size once created, #less memory -->performance


# a,c,*b=1,2,3,4,5
# print(a)
# print(b)
# print(c)
# print(type(a))

# a=(12)
# print(type(a))
# print(a)



# a="hello"
# len(a)
# a.upper()

#range :the range  type represent sequnce of number which is immuable,commonly used for loop
# a=range(3,7) #range(start,end,step)#3,4,5,6
# print(a[0])
# print(type(a))

#set :mutable,unorder,donot allow duplicate 
# a={1,2,3,"sujan","ram",2,2,2}
# # print(type(a))
# # print(a)
# # a.add("hari")
# # a.update({"manoj",55})
# # a.remove("manoj")
# a.discard("manoj")
# print(a)

# a={1,2,3,4,5}
# b={2,4,6,8}
# a.intersection_update(b) #2,4
# print(a)

#frozenset :
a=frozenset({1,2,3,4,5})
print(type(a))
b={2,4,6,8}

v=a.intersection(b)
print(v)



