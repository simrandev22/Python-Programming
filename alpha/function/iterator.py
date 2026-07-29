#iterator : Iterator is an object  that contain countable number value (iterate over collection of data ) Eg: list,str,tuple ,set,dict

# a=["sujan","ram","hari"]
# for i in a: #iterable
#     print(i)


#high order function 

# a=["sujan","manoj",'ram',"davidd"]
# print(max(a,key=len))

#three  built in high order function:
#map :the function excuted a specific function on each element of iterable 


# def show(a):
#     return a*5

v=[1,2,3,4,5] #[1,4,9,16,25]


# var=map(show,v)  #map(function,iterator)
# result=list(var)
# print(result)


abc=lambda a:a**2
var=map(abc,v)
print(list(var))

# result=list(map(lambda a:a-2,v))
# print(result)


#filter --> this is function which is used to filter out the element of iterable 
# a=[1,2,3,4,5,6,7,8] #[2,4,6,8]

# def show(a):
#     return a%2==0

# var=filter(show,a)
# print(list(var))

#reduce
# from functools import reduce

# a=[1,2,3,4,5]

# def show(x,y): #15
#     return x*y 

# var=reduce(show,a)
# print(var)