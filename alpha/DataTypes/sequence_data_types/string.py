#string  -->sequence of character enclosed in eithre single quote('') or double quote("") or triple quote

# a="sujan"
# print(type(a))
# print(a)

#string immutable: once we created, the string cannot be modifed in origin place
value="my name is sujan"
b=value.replace("sujan","ram")
print(b)

value='he said," i want to learn django"'
value="what's"
value='''hello sipalaya,
       i want learn django'''
# print(value)

# value="sujan 12 thadarai"
# # len()#length of character
# a=len(value)
# print(a)

#index -->the way of accessing  element by thier position
# syntax: variable_name[poistion]

# value="my name is sujan thadarai" #-1-2-3-4-5

# print(value[20])

#slicing : the way of accessing part of string,list,
# syntax : variable_name[start:end:step]
# value="my name is sujan"
# #eman ym

# #eman
# print(value[6:2:-1]) #eman
# print(value[::-1])


#name
# print(value[3:7])
# print(value[3:10:2]) #nm s

#eman
# print(value[6:2:-1]) #eman


# print(value[3:])
# print(value[:3])
# print(value[::])
# print(value[::-1])

#all string method -->

# value="my NAME ß is sujan"

# print(value.capitalize())
# print(value.title())
# print(value.upper())
# print(value.lower())
# print(value.swapcase())
# print(value.center(70,"-"))
# print(value.replace("sujan","ram"))

# print(value.casefold())

value="sujanthadarai710@gmail.com"
print(value.split('@'))

# value="   welcome   "
# value="!!!!!welcome!!!!"

# value=input("enter your domain name : ")
# print(type(value))
# print(value.lstrip('www.').rstrip(".com"))

# print(value.strip("!"))
# print(value.rstrip("!"))

# var="""
# Python is an interpreted, object-oriented, 
# high-level programming language with dynamic semantics.
# Its high-level built in data structures, combined with dynamic 
# typing and dynamic binding, make it very attractive for Rapid Application Development,
# as well as for use as a scripting or glue language to connect existing components together. 
# Python's simple, easy to learn syntax emphasizes readability and therefore reduces the cost
# of program maintenance. Python supports modules and packages, which encourages program modularity
# and code reuse. The Python interpreter and the extensive standard library are available in source or binary form without charge 
# for all major platforms, and can be freely distributed
# """
# user=input("enter your word:")

# a=var.count(user)
# print(f"your word is repeated {a} times")




# var="12myname12"
# print(var.find("i")) #it find index
# print(var.startswith("My"))
# print(var.endswith("n"))
# print(var.isalnum())
# print(var.isalpha())
# print(var.isascii())
# print(var.isupper())
# print(var.islower())
# print(var.isidentifier())

a="www.ram.com"
# print(a.rstrip(".com").lstrip("www."))
print(a.removeprefix('www.').removesuffix(".com"))


