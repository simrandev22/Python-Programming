#file handling :
#file :file is collection of data or information  to store permanently
#text file :.txt,.py,..csv,.json,store in form character
#binary file  :used to store in the form of byte : .png,.jpg,.mp3

#file handling :
# perform some function such as create,read,write,append,remove in that file 

#step 1: open file
#step 2: perform some operation on that file
#step 3 : close that file
#this above is called file handling

# syntax:
# f=open(file_name,"mode")
# open : function of opening the file
#mode : purpose of opening file

#x-->create
#r -->read
#w-->write
#a -->append
#r+
#w+
#a+

# f=open("msg.txt",'a')
# f.write("\nsipalaya info tech")
# print(f.read(10))
# print(f.readline())
# print(f.readlines())

# f=open("msg.txt","r+")
# print(f.read())
# f.write("hello world")


#what happen when we donot close file ?
#data will corrupt
#memory wastage


"""try:
    f=open("msg.txt",'w')
    print(f.read(10))
finally:
    f.close()"""
# print(f.closed)

#with statment

# with open("msg.txt",'w') as f:
#     print(f.read(20))
#     print("hello")


#tell()
#seek()

f=open("msg.txt",'r')
a=f.read(6) #hello
f.close()

import os
os.remove("msg.txt")
# print(f.tell())
# print(f.read(5))
# f.seek(10)
# print(f.tell())
# print(f.read(10))




    
    
    





