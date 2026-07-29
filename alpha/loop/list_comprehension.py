#list comprehension -->it is used to clean the  program in an error in one line

"""
syntax:
[expression for item in iterable]

"""

a=["sujan","ram","hari","sumann"]
# b=[5,3,4,6]
"""
var=[] 
for i in a:
    var.append(len(i))
    
print(var)
"""
# var=[len(i) for i in a]
# print(var)

"""
a=[3,1,4,2]
# op=[5,3,6,4]
op=[] #[5]

for i in a: #
    op.append(i+2)
    
print(op)
"""


# a=[3,1,4,2]
# op=[i+2 for i in a ]
# print(op)
"""
a=[1,2,3,4]
b=[1,2,3,4]
# op=[2,4,6,8]

op=[]
for i in range(len(a)): #range(4)#0,1,2,3
    op.append(a[i]+b[i]) 
    
print(op)
"""

# list if comprehension
# syntax : [expression for item in iterable if condition]

# a=[1,2,3,4,5,6]
# # op=[2,4,6]
# # op=[]

# # for i in a:
# #     if i%2==0:
# #         op.append(i)
# # print(op)


# op=[i for i in a if i%2==0]
# print(op)


#elif list comprehension:
# syntax:[expression if condtion else condtion for item in iterable]
a=[1,4,5,2,4]
# op=["odd",'odd','odd',"even",'even']

# op=[]
# for i in a:
#     if i%2==0:
#         op.append("even")
#     else:
#         op.append("odd")
a=[3,1,4,2]
# print(op)

# op=["even" if i%2==0 else "odd" for i in a]
# print(op)
        
