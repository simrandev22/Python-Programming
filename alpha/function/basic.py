#function : A function is a block of code that perform  a specific task whenever we call it

#function type : two type -->
#built in function :those function which are predefine and precoded in python
#eg : print(),min(),max(),sum(),int(),range(),list() 
# print(min(3,5,6,False))

#user define function : 
# we define a function with the def keyword

# syntax
# def function_name():
#     #body of code
    
# function_name() #calling a function


# def show():
#     print("hello sipalay")
#     print("i want to be full stack developer")
    
# print("other some imp code is here")
# show()
# print("end")

# def show(a,b): #show(argument: formal argument)
#     c=a+b
#     print(c)
    
# show(2,3)  #show(actual argument)

# show(5,6)

# show(99,11)


# name=int(input("enter your name : "))

# print(type(name))


#write a python function to create multiplication table from given number 


num1=int(input("enter your value : "))
    
def show(a):#num=a=3
    for i in range(1,11):
        print(f"{a} x {i}={a*i}")
        
show(num1) #a=3

print("welcome to another multiplication")
show(9)    



#return statement:Exit a function and return or print  a some value 
#end the execution of function and result value

"""def show(a,b): #a=5
    v=(a+b)/2
    return v
    

 
print(f"given number of average value is {show(4,6)}")
"""
#after return statement are not executed
#return statement cannot be use outside function


def square(abc):
    v= abc*abc
    return v
    

print(square(7))


show(7)

