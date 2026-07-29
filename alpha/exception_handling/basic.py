#exception handling in python :
#it is the process of responding  unexepted event is occur when program is run

# syntax
"""
try:
    #block of code
    
except:
    #error message
"""
"""
try:
    def show():
        print("hello world")
        
    show()
except:
    print("some error occur")

print("some imp code is here")"""

#error :mainly three types:
#syntax error : occur when code rule violate
#logical error : the programm run and product incorrect output

#run time error : occur when program is run
# IndexError
# TypeError
# ZeroDivisionErro
# NameError
# KeyError

"""try:
    def show():
        print(3/0)
        
    show()
    
# except TypeError:
#     print("string and int cannot be add ")
# except ZeroDivisionError:
#     print("you cannot divide by zero")   
# except:
#     print("error occur")

except Exception as e:
    print(str(e))"""
    
    
#finally : always excuted 
# def show():
#     try:
#         print("hello sipalaya"+3)
#     except:
#         print("error occur")
#         return 1
#     finally:
#         print("some imp code is here")
    
# show()