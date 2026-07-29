#Write a Python function that takes a list of integers as input and returns a new list with the elements sorted in descending order, but with all odd numbers appearing before all even numbers

# a=[4,6,2,3,5,1,7]
# [7,6,5,4,3,2,1]
# [7,5,3,1,6,4,2]

# value=input("Enter your list of integer : ")# 3 4 5 1 2 6 7
# value=value.split() # ["3","4","5","1","2"]
# value=list(map(int,value) )  #[3,4,5,1,2,6,7]

# result=sorted(value,reverse=True) #[7, 6, 5, 4, 3, 2, 1]
# print(result)


# def show(var): #var=result=[7, 6, 5, 4, 3, 2, 1]
#     even=[]
#     odd=[]
    
#     for i in var:
#         if i%2==0:
#             even.append(i)
#         else:
#             odd.append(i)
                   

import keyword
print(keyword.kwlist)


# def len(a,b):
#     print(a+b)
    
# len(3,4)
# a="ram"
# print(len(a))




# output=list(filter(lambda x : x%2!=0,result))+list(filter(lambda x : x%2==0,result))
# print(output)



