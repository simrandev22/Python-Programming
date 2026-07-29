# Task:
# write a program to display all prime number within an interval
# start=10
# end=20
# output=[11,13,17,19]
'''
a=7
for i in range(2,a): #2,3,4,5,6
    if a%i==0:
        print("not prime")
        break
else:
    print("prime number")
'''


start=int(input("Enter your start point : ")) #10
end=int(input("Enter your End point :")) #20

for a in range(start,end+1): #10,11,12
    for i in range(2,a):#2--12
        if a%i==0:
            break
    else:
        print(a) #11,13
    
    
