class Quize():
    def __init__(self,question,answer):
        self.question=question
        self.answer=answer
        
    
question_list=[
    "what is the full form of OOP?\n a)Object Oriented python\n b)object oriented programming \n c)None \n d)Both",
    "what is the full form of ABC?\n a)apple ball cat \n b) apple book cow \nc) abstact base class\n d) None",
    "what is Dry in coding?\n a)Donot repeat Yourself \n b)error\n c)both \n d)None"
]
     
quize_list=[
    Quize(question_list[0],"b"),
    Quize(question_list[1],"c"),
    Quize(question_list[2],"a"),
    
    ] 

def show(value):#value =question_list
    score=0
    for i in value: #i=Quize(question_list[0],"b"),
        
        user=input(f"{i.question}\n :")#b
        if user== i.answer:
            score+=1
            
    print(f"total score is {score}/{len(question_list)}")
        

show(quize_list)