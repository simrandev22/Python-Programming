#
age=2
# basic shorthand if
# if age >=18:print("you can vote")
    
#shorthanded if else (ternary operator)
"""if age >=18:
    print("you can vote")
    
else:
    print("you cannot vote")
"""
# syntax
    
# true_condtion if conditon else false_statement : 
print("you can vote") if age>=18 else print("you cannot vote!!!")


#nested short-handed -->it is complex so not recomendation

a=60

if a<10:
    print("small")
    
elif a<20:
    print("medium")
    
else:
    print("large")


print("small") if a<10 else print("medium") if a<20  else print("large")