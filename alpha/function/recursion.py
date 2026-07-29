#recursion --> a function calling iteself again and again to complete a value

# def show(n): #n=0
#     if n==5:
#         return
#     print("hello world",n) #hello world 0
#     show(n+1)              #hello world 1
    

# show(0)
#5! -->5x4x3x2x1 = 5x4! -->5x(5-1)! =120
#4! --> 4x 3x2x1=24 =4x3! -->4x(4-1)!  -->n! =nx(n-1)!
#3! -->3x2x1

def fact(n): #2
    if n==0 or n==1:
        return 1 #stop case (stop condition)
    return n*fact(n-1) #5*4*3*2*1

print(fact(5))






