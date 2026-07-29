#inheritance --> a calass that inherit all method and attribute from another class
#creating a new class based on exisiting class

#parent class -->base class
#child class -->derived class

# type of inheritance 
#single inheritance
#mult-level inheritance
#multiple inheritance
#hierachical inheritance
#hybrid

#single inheritance

# class A(): #parent class
#     def show1(self):
#         print(" i have feature one ")
        
        
# class B(A): #child class
#     def show2(self):
#         print("i have a feature two")
        
# ob=B()
# ob.show2()
# ob.show1()

#multi-level inheritance(single level )

# class A(): #grand parent
#     def show1(self):
#         print(" i have feature one ")
        
        
# class B(A): #parent
#     def show2(self):
#         print("i have a feature two")
        
# class C(B): #child
#     def show3(self):
#         print(" i have a feature 3")
        
# ob=C()
# ob.show3()
# ob.show2()
# ob.show1()

#multiple inheritance (mixins)
# class A(): #mother
#     def show1(self):
#         print(" i have feature one ")
        
        
# class B(): #father
#     def show2(self):
#         print("i have a feature two")
        
# class C(A,B): #child
#     def show3(self):
#         print(" i have a feature 3")
        
# ob=C()
# ob.show1()
# ob.show2()
# ob.show3()

# hierachical inheritance
# class A(): #parent
#     def show1(self):
#         print(" i have feature one ")
        
        
# class B(A): #child1
#     def show2(self):
#         print("i have a feature two")
        
# class C(A): #child 2
#     def show3(self):
#         print(" i have a feature 3")
        
# ob=C()
# ob.show1()
# ob.show3()

# ob=B()
# ob.show2()
# ob.show1()

