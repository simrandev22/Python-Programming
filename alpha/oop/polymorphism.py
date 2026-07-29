#polymorphism -->poly means many , morphism means form
# occurence of something in multiple forms
#one things behave in different way

# a="sujan"
# b="ram"

# print(len(b))

#duck type
#compile time polymorpishm(method overloading)
#run time polymorphism(method overriding)
#operator overloading


# duck type :if it walks like a quck and quack like quck, then it must be a duck

"""class A:
    def show(self):
        print(" i want to learn django")
        
        
class B:
    def show(self):
        print("i want to learn python")
        
        
jeevan=A()

jhabilal=B()

def display(var):#var=jeevan
    var.show() #jeveen.show()
    
display(jeevan)
"""



#method overloading : class contain more then one method with same name but different paramerter


"""class A():
    def show(self):
        print("hello sipalaya")
        
    def show(self,a,b): #second defination overide first
        print(a+b)
        
    def show(self,a,b,c): #third defination overide the second
        print(a+b+c)
        
ob=A()
ob.show(2,3,2)"""
# solution
"""class A():
    def show(self,a=None,b=None,c=None): #show(a=2,b=3,)
        if a!=None and b!=None and c!=None:
            s=a+b+c 
            
        elif a!=None and b!=None and c==None:
            s=a+b 
        elif a!=None and b==None and c==None:
            s=a 
        elif a==None and b==None and c==None:
            s="hello sipalaya"
            
        print(s)
               
ob=A()
ob.show(1,3,6)"""


#method overriding :
# whenever we writting method name with same signature in parent and child 

"""class A(): #parent
    def show(self):
        print("this is parent class")
        
class B(A): #child
    def show(self):
        super().show()  #super method which is used to access method of parent class
        print("this is child class")
        
ob=B()
ob.show()
"""

# operator overloading : when the same operator is allowdd to have different parameter

# print(2 + 2)
# print("2"+ "2")
# print([1,2,3]+[1,2,3])

# class A():
#     def __init__(self,x):
#         self.x=x
        
        
#     def __add__(self,other):
#         return self.x + other.y
    
#     def __sub__(self,other):
#         return self.x - other.y
    
    
# class B():
#     def __init__(self,y):
#         self.y=y
        
# a=A(4)
# b=B(3)

# print(a + b)


#dunder function(magic funciton)
#__init__
#__str__

class A():
    def __init__(self,name):
        self.name=name
        
    def __str__(self):
        return "hello " + self.name  
        
        
ob=A("hari")
print(ob)

        
    