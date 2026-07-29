#decorator --> it is just function which takes another as argument and add some functionality and return to another function


# def outer(a): #func=show
#     print("this is outer function")
#     def inner():
#         print("this is inner function")
#         a() #show()
        
#     return inner

# @outer
# def show():
#     print("this is another argument function")
    
# show()

# def show():
#     print("hello world")
    
    
# var=outer(show)

# var()


# def show():
#     pass

# show()


#step 1 : 

# def show():
#     print("hello")
#     return "sujan"
    
# print(show())

#step 2:everything is object in python

"""def show():
    print("hello sipalaya")
    
a=show
a() #show()
"""
#step 3 : nested function : a function inside another function

"""def outer():
    print("this is outer function ")
    
    def inner():
        print("this is inner function")
        
    inner()
    
print("hello")   
outer()

    """
    
#step 4 : a function can take another function as argument

"""def outer(func):#func=show
    print("this is outer function ")
    
    def inner():
        print("this is inner function")
        func() #sh
       
        
    inner()
    
def show():
    print("this is argument function")
    

outer(show)
"""


def outer(func):#func=show
    print("this is outer function ")
    
    def inner():
        print("this is inner function")
        func() #show()
       
        
    return inner
    
# def show():
#     print("this is argument function")


# var=outer(show) #inner =var
# var()

@outer
def show():
    print("this is argument function")
    
show()


@outer
def hello():
    print("okey")
    
hello()



    



    


