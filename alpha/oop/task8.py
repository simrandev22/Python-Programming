class A():
    def show(self):
        print("This is A Feature")

class B(A):
    def show(self):
        print("This is B Feature")
        super().show()

class C(A):
    
    def show(self):  
        print("This is C Feature")
        super().show()

class D(B,C): #ob-->D-->B-->C-->A
    def show(self):
        
        print("This is D Feature")
        super().show()
        
ob=D()
ob.show()