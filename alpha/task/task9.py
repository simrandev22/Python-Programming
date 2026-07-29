#Implement a Circle class that uses property decorators to ensure the radius is always positive.

# Requirements:

# Create a Circle class with radius as its attribute

# Use property decorators (@property and @radius.setter) to manage access to the radius

# Ensure the radius cannot be set to a negative value

# Include a method to calculate and return the area of the circle (area = πr², use π = 3.14)

# The radius should be accessible as if it were a normal attribute, but with validation

class Circle:
    def __init__(self,radius):
        self.__radius=radius
        
        
    @property
    def radius(self): #getter
        return self.__radius
    
    @radius.setter #setter
    def radius(self,value):
        # assert value>0,f""
        if value >0:
            self.__radius=value
        else:
            raise ValueError("radius must be positive")
        
    @property  
    def area(self):
        return 3.14 * (self.__radius**2)
        
    
    
ob=Circle(7)

ob.radius=8
print(ob.radius)

print(ob.area)
        
    