#class -->blueprint of creating something (object)
#class is group of attribute and method 

#attribute -->it represent variable that contain data
#type variable :class variable/static variable,instance variable

#method  : it is similar to function that perform some task 
#type of method :
# instance method ,class method ,static method

#instance variable :variable whose separated copy file created for every object
#define or intaialize using constructor with self parameter

# class Student():
#     def __init__(self,name):
#         self.name=name #instance variable 
        
#     def show(self): #instance method 
#         print(f"my name is {self.name}")
        
        
        
# ob=Student("sujan")
# ob.name="david"
# print(ob.name)


# ob1=Student("ram")
# print(ob1.name)


#class variable  : those variable whose single copy of file is created for everyobject
#define or initize usind constructor with cls paramert
# class Student():
#     school="managala" #class variable
#     def __init__(self,name):
#         self.name=name #instance variable 
    
#     @classmethod #class method
#     def show(cls):
#         print(f" my school name is {cls.school}")
        
        
        
# ob=Student("sujan")
# Student.school="united"
# ob.show()


# ob1=Student("ram")
# ob1.show()


#static method

# class Student():
#     @staticmethod
#     def show(a,b):
#         print(a+b)
        
        
# ob=Student()
# ob.show(2,3)
