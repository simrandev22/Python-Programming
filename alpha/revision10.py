#Login Authentication
# Input: Username, Password

# Logic:

# If username matches:

# If password correct → Welcome

# Else → Wrong password


# username=input("Enter your username : ")
# password=input("enter your password :")

# if username=='sujan':
#     if password=='1234':
#         print("welcome to our home page")
#     else:
#         print("wronge password")
# else:
#     print("wronge username ")
    
    
# if username=="sujan" and password=="1234":
#     print("welocome")
    
# else:
#     print("invalid username or password")
    


# Loop : looop are use to  repeat instruction
#loop is programming structure  that repeat block of code multiple time on condition match or iteration 

#for loop 
#while loop 

#for loop :
#loop is used to repeat pretermine number
#used for sequence traversal (eg:list,str,set,dict ,range etc.)

# syntax

# for items for iterable:
    #block of code
    
# a=["sujan","ram","hari","syam","manoj"] #
# var="sujan"#01234

# for i in var:#0123
#     print(i)


# a={
#     "name":"sujan",
#     "age":99
# }

# for i,j in a.items():
#     print(i,j)


#range : 
# syntax : range(start,end,step)

# for i in range(10): #range(0,10,1)
#     print(i)

# for i in range(10,0,-1):#10,9,8,7-->1
#     print(i)

'''
1x2=2
2x2=4
3x2=6


10x2=20

'''

# a=int(input("enter your number : "))
# for i in range(1,11):#0,1,2,3,4,5,6,7,8,9
#     # print(a,'x',i,'=',a*i)
#     print(f"{a}x{i}={a*i}")

# 2,4,6,8,10

# a=["sujan","ram","hari"]
# for i in a:
#     print(len(i))

#if statement inside loop

# for item in iterable:
#     if conditon:
        #block of code
        
# a=[3,2,1,4,5,6,9]
# # op=[2,4,6]
# op=[] #3,6,9

# for i in a:#3
#     if i%2==0:
#         op.append(i)
        
# print(op) 

"""a=["sujan","ram","syam","manoj","Suman"]
# op=["sujan",'syam"]
op=[]

for i in a:
    if i.upper().startswith('S'):
        op.append(i)
        
print(op)"""
        
        
# for item in iterable:
#     if condition:
#         #block of code
#     else:
#         print("else")

"""a=[12,4,3,4,1]

for i in a:
    if i%2==0:
        print(i,"even")
        
    else:
        print(i,'odd')
     """  
     
#
# print("s" in "sujan")

a=input("enter your word : ") #hello
for i in a:
    if i in "aeiou":
        print(i,"is a vowel letter")
    else:
        print(i,"is a consonant")
        
    
    