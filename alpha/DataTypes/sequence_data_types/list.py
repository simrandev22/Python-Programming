#list -->List is  collection of data items(data structure) which is mutable(changeable),order,allow duplicate

#order -->it maintain the order of data insertion

# name="sujan"
# a=12
# b=3.3
# c=True

# v=["sujan",12,3.3,True]
#index : the way of accessing element py thier position :0,1,2,3,4
#syntax : variable[position]
# print(v[3])

#slicing : the way accessing part of string,tuple,list
# syntax : variable_name[start:end:step]
# print(v[1:3])
# print(v[2:])
# print(v[:3])
# print(v[::-1])
# print(v[::])

# a=["sujan","ram",2,44,66,"sujan"]

# b=a #reference 
# b=a.copy() #copy
# a.append("new data")

# print(b)
# print(a)

# print(len(a))
# a[0]="david"
# print(a)
# 
# a.append(["hari",45])
# a.extend([23,"david",True])
# a.insert(1,"hello")
# a.pop(3)
# a.remove(44)
# del a[0]
# a.clear()

# del a
# print(a)

# a=[3,5,6,8]
 #[8,6,5,3]
# print(a[::-1])
# a.reverse()
# var=list(reversed(a))
# print(a)
# print(a.index(3))
# a.sort(reverse=True)
# print(a)

# b=sorted(a,reverse=True)
# print(b)
# print(a)

# b=sorted(a)
# print(a)
# print(b)

# a=["sujan","ram","hari"]

# var="-".join(a)
# print(var)
# print(type(var))


# a="my  name is  sujan"
# print(a.replace(" ","_"))
# print(a.replace("  "," "))
# # b="my_name_is_sujan"
# a="my  name is  sujan"
# op="my name is sujan"

# a=input("enter your sentence : ")
# b=a.split() #['my', 'name', 'is', 'sujan', 'ram']
# print(f"total word in sentence is: {len(b)}")

# a=input("Enter your sentence : ")
# b=a.split() #['my','name','is','sujan']
# b=b[::-1] #['sujan','is','name','my']
# b=" ".join(b) #"sujan is name my"
# print(b)
# # b="sujan is name my"




#nested -->one inside another
#nest list -->one list inside another list
# a=["sujan",'hari',"ram",['manoj','suman'],"david"]

# print(a[3][0])



