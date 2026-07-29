#module  : a module is a file that contain python code(variable,def,class,for,runnable code ) that can be reuse in other python program




#main purpose of module:
#code reuse
#code organization
#faster debugging and maintainence

#three type of module :
# 1.built in module :predefine or precode python(that come with comes)
# import random

# a=random.choices([1,2,3],k=2)
# print(a)

# import keyword
# print(keyword.kwlist)

# import calendar
# print(calendar.month(2025,4))
# print(calendar.calendar(2025))

# import datetime

# print(datetime.datetime.now().time())


# from math import *

# v=sqrt(36)
# # f=math.factorial(5)
# r=radians(30)
# f=sin(r)
# print(floor(3.999))  #//
# print(ceil(3.0001))
# print(round(3.136,2))
# print(f)


#module alising : as
#to improve readability :

# from math import sqrt as a 

# print(a(36))
# import math
# print(dir(math))



#2. user define module :
#3 .external module : module that are import form third party file

#pip -->prefer installer program ,package manager for python 


#script,module,package,library
 #package
# folder -->__init__.py
#        -->hello.py (module)
#        -->ram.py(module)
        # -->file.py(nodule)
        
       
# #library -->100 of module
# --> package1(folder1)
#          -->package 2(folder 2)
#          -->package 3 (folder)
        
