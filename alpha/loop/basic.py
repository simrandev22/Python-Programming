#loop : 
'''
loop are used to repeat instruction
loop is pragramming structure that repeat a block of code multiple time based  conditon or number of iteration
#type of loop:
# for loop 
#while loop
'''

#for loop :
#loop is used to repeat pre-determine number
#used for seequential traversal(eg:list,set,str,dict ,range)


'''
syntax:

for items in iterator:
    #block of body
'''

# a=["sujan",'ram','hari','syam'] #0,1,2,3

# b=[]

# for i in a:
#     if i.startswith('s'):
#         b.append(i)
        
        
# print(b)


# a="sujan"
# for i in a:
#     print(i)


# a={
#     "name":"sujan",
#     'age':44
    
# }

# for i,j in a.items():
#     print(f"key ={i} value={j}")


#range

# for i in range(5,0,-1):#range(start,end,step) #0,1,2,3,4,5,6,7,8,9
#     print(i)

# for i in range(10):#0,1,2,3,4,5,6,7,8,9
#     print("sujan",i)


#multiplication table 
"""
2 x 1=2
2 x 2=4
2 x 3 =6
2 x 4=8
2 x 5=10
2 x 6 =12
2x7=14
2x8=16
2x9=18
2x10=20
"""



# for i in range(1,11):#1,2,3,4,5,6--->10
#     print(2,"x",i,"=",2*i)


# a=[1,2,3,4,5,6,7]
# # b=[2,4,6]
# b=[]
# for i in a:
#     if i%2!=0:
#         b.append(i)
        
# print(b)

#while loop : -->run until condition is true

# syntax:
# while condition:
    #block of code
    
    
# while True:
#     print("sipalaya")

# c=1 #start 
# n=2
# while c<11: #end point
#     print(n,"x",c,"=",n*c)
#     c+=1 #step



secret="sujan"
guess="" 
count=0

while count<5:#False
    guess=input("enter  your guess :") #aasdf
    
    if guess==secret:
        print("your guess is correct !!!")
        break
    
    count+=1
    

else: 
    print("your limit is over")   
