#Abstraction : the process of handling complexity by hiding unnecessary data from user and show only service

# from hello import multiply

# print(multiply(3,4))


# to accieve abstraction we use abstract class and abstract method

#abstract class : it is blueprint of other class 

#abstract class : a class contain one or more than one abstract method 
#abstract method : a method that has decleration but doesnot implementation

from abc import abstractmethod,ABC

class A(ABC):
    
    @abstractmethod
    def register(self):
        pass
    
    
    def home(self):
        print("hello")
    
    
    
    
# class B(A):
#     def display(self):
#         print("hello this is self")
        
#     def show(self):
#         print("hello okey")
        
    
        
# ob=B()
# ob.display()


class D(A):
    def hello(self):
        print("hello")
        
    def show(self):
        print("hello")
        
        
    def register(self):
        print("this is register")
   
        
ob=D()
ob.hello()
ob.home()