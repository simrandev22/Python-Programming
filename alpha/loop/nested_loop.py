#nested loop :loop inside another loop
"""a=["sujan","ram","hari","manoj"]
for i in a:
    print(i) #sujan
    for j in i:#s
        print(j) #s
                 #u
                 #j
                 #a
                 #n"""
"""                 
a=[1,2,3,4]
b=[2,4,6,8]

# op  =[2,4]
op=[]  #[2,]

for i in a: #2
    for j in b: #2,4,6,8
        if i==j: #2==2
            op.append(i)     
            
print(op)

"""

# a=["sujan","ram","hari"]
# for i in a:
#     print(i)
#     for j in i:
#         print(j)


a=[3,6,1,4,2,5,44,11]

# a.sort()
# print(a[-2])

for i in range(len(a)-1): #0,1,2,3,4
    for j in range(i+1,len(a)): #1,2,3,4,5
        if a[i]>a[j]:
            a[i],a[j]=a[j],a[i]
            
print(a[-2])


