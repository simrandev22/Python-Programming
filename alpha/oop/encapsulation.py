#encapulation -->the wrapping data(attribute) and method with in single unit
#hiding internal state object and restrict direct access from outside

#main advantage :
#data secure
#data hiding 
#control access to the data


#encapsulation is achieved by using access modifier and property decorator

#access modifier
# restrict variable and method access globally by making private and protected

#public accesor : attribute and method are accessible from outside class
#private -->attribute and method are accessible only with in that class, __variable_name
#protected -->attribute and method are accessible only with that class and subclass, _variable_name


#example:
#private accesor
"""class Student:
    def __init__(self):
        self.__name="sujan" #private variable
        
    def  show(self): #private method 
        print(f"hello sipalaya my name is {self.__name}")
        
    # def display(self):
    #     self.__show()
        
    
        
        
ob=Student()
# print(ob.__name)
# print(ob._Student__name)
print(ob.__dict__)
"""
#protected
"""class Student:
    def __init__(self):
        self._name="sujan" #private variable
        
    def  show(self): #private method 
        print(f"hello sipalaya my name is {self._name}")
        
    # def display(self):
    #     self.__show()
        
    
        
        
ob=Student()

class B(Student):
    def show(self):
        print("hello sipalaya, this is subclass ",self._name)
        
v=B()
v.show()"""




#proporty decorator :
#it also control access of data 
# access method like attribute 

class Student():
    def __init__(self,name):
        
        self.__name=name
        
    @property 
    def show(self):
        print(f"hello {self.__name}")
        
    @show.setter
    def show(self,value):
        self.__name=value
        
    @show.deleter
    def show(self):
        del self.__name
        
    
        
        
ob=Student("hari")

ob.show="syam"
ob.show

