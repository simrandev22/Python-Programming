#string 
# sequnce data type
#  012345
# a="sujan"
#  -5-4-3-2-1

# index : the way access value from thier position
# variable_name[position]
# print(a[3])
# print(a[-2])

# slicing -->the way of access part of value from squence data type str,list,tuple,range
# syntax: variable_name[start:end:step]
#  01234567
# a="hello sipalaya" #hello
# print(a[0:5:1])#
# print(a[0:5])
# print(a[:5])
# print(a[5:])
# print(a[0:9:2]) #hlosp #0246
# print(a[::])
# print(a[::-1])

# a="my name is sujan" #my_name_is_sujan

# print(a.count("i"))


# Task :
'''
Count Vowel in a sentence 

take sentence from input
counts and display the number vowel(a,e,i,o,u)

'''

# sentence=input("enter your sentence : ")

# total_count=sentence.count("a")+sentence.count("e")+sentence.count("i")+sentence.count("o")+sentence.count("u")
# print(f" Total vlowels : {total_count}")


# a="sujan"
# b=2
# print(a*b)

# Using escape character in string (newline,tab,blackslash,etc.
#\n -->new line
# \t -->new tab
# \v,\f,\000,\xhh
# \b -->backspace
# \r -->carraga return
# \
# \\
# a="hello \"world\""
# a='what\'s up'

# name="sujan"
# age=88
# # var=f"my na\b\bme is {name} \nand age is \t{age}"
# var="hellooo \rworldd"
# print(var)

# import time

# for i in range(5,0,-1):
#     print(f"count down {i}",end=" ") #count down 2
#     time.sleep(1)

# ram said ,"i want to learn django"
# var="ram said,\"i want to learn django\""
# var='ram\'s book'
var="my name is sujan \ \\ nepal"
print(var)