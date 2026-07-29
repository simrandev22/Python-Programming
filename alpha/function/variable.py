#variable -->container which is used to store a value 
#type of variable :
# global variable : a variable which declare outside the function
#local variable : a vairable which is declare inside the function


"""course="python" #global variable 


def show():
    course="django" #local variable
    print(course,"inside the function")
    
show()
print(course,"outside the function")"""

# a=20
# def show():
#     x=60
    
#     print(x,"local variable inside function")
#     print(a,"global variable inside function")
    
# show()

# print(a,"global variable outside function")
# print(x,"local variable outside function")


"""a=20

def show():
    global a
    a=a+1
    print(a) #can call global variable inside the function  but cannot be reassign
    
show()
"""


a=[1,2,3,4,5]
# b=15
# b=sum(a)
# print(b)

b=0 #3

def show(a): #a=a=[1,2,3,4,5]
    global b
    for i in a:
        b+=i
        
        
    print(b)
    print(a)

show(a)

    