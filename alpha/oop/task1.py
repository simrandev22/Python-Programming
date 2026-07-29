# Write a Python program to create a person class. Include attributes like name, country and date of birth. Implement a method to determine the person's age

import datetime


class Person:
    def __init__(self,name,country,dob):
        self.name=name
        self.country=country
        self.dob=datetime.datetime.strptime(dob,'%Y/%m/%d')
        
    def calculate_age(self):
        print(f" my name is {self.name} and i m from {self.country} and my age is {datetime.datetime.now().year-self.dob.year}")
        
ram=Person("sujan","nepal",'1999/03/20')
ram.calculate_age()