#argument : an argument is a value that is passed to a function whenver we call it

#four type of argument:
# positional argument
# keyword argument
# default argument
# arbitary argument


# positional argument

"""def show(name,age):
    print(f"my name is {name}")
    print(f"my age is {age}")
 
    
    
show("ram",77)"""

#keyword argument
"""def show(name,age):
    print(f"my name is {name}")
    print(f"my age is {age}")
 
    
    
show(age=44,name="hari")"""

#default argument :

# def show(name,age,school="mangala"):
#     print(f"my name is {name}")
#     print(f"my age is {age}")
#     print(f"my shool name is {school}")
 
    
    
# show("hari",88)
# show("ram",99,"united")

#arbitary argument (variable-length argument )
#position arbitry argument
#keyword arbitary argument


#positional arbitry argument:
# an argument prefix with single asterisk(*)


"""def show(x,y,*a):
    print(a)#(3,4,5,6,9)
    print(x)
    print(y)
    
    
show(3,4,5,6,9)"""

#keyword arbitry argument : an argument prefix with double astrisk(**)

def show(*a,**b):
    print(a)
    print(b)
    # for i in b.items():
    #     print(i)
    
show(1,2,3,4,name="sujan",age=99,roll=55)




