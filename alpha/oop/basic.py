#main programing paradigms support in python : 
#procedural programming 
#oop : object oriented programming : organized code into object

#oop 

#map in real world sceanrios
#it match our variable in real world entites
#python use class and object  to represent in real world concept

#class  : blueprint of object, template of creating object,group of object 
#object : instance of class

#class :it is group of attribute and method 

#attribute : attribute represent variable that contain
#method : it is similar to function  that perform specific task 

# syntax : 
    
# class ClassName:
#     #code 
    
# ob=ClassName()

"""
class Student():
    def __init__(self,name,age): #it is special method which is used to initilize the value in variable
        self.name=name #attribute/variable
        self.age=age
    
    #self is a refernce (pointer ) to the current instance of class(object)
    def show(self,value): #method 
        print(f"my name is {self.name} and age is {self.age} and value is {value}")
        
        
R1=Student("sujan",99) #object
R1.show(4999)

R2=Student("ram",88)
R2.show()

R3=Student("hari",99)
R3.show()

"""

#shopping system : attribute : product_name,price,qty
                #   method : total_price()
# Write a Python program to create a class representing a Circle. Include methods to calculate its area and perimeter. #attribute -->radius
                
"""class MyShop:
    def __init__(self,prodcut_name,price,qty):
        assert price > 0,f"your price {price} cannot be negative value"
        self.product_name=prodcut_name
        self.price=price
        self.qty=qty 
        
    def total_price(self):
        
        print(f"Your product is {self.product_name} and Your total price is Rs.{self.price*self.qty}")
        
        

p=MyShop("pen",10,12)

p.total_price()
"""

# book=MyShop("book",300,4)
# book.total_price()


#  Write a Python program to create a class representing a Circle. Include methods to calculate its area and perimeter. #attribute -->radius
# 2pir
# pir^2
class Circle():
    def __init__(self,radius):
        self.radius=radius
        
    def area(self):
        print(f"area of given radius is {3.14*self.radius*self.radius}")
        
    def perimeter(self):
        print(f"perimeter of given radius is {2*3.14*self.radius}")
        
r1=Circle(7)
r1.area()
r1.perimeter()


r2=Circle(30)
r2.area()
r2.perimeter()


#foundamental concept of oop (four piller oop)
#inheritance
#polymorpshism
#encapsulation
#abstraction

