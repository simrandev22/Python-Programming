

#  Task: Create two base classes:

# # Employee with attributes name and employee_id.
# # Company with attributes company_name and location.
# # Create a derived class Manager that inherits from both, adds a department attribute, and implements a method show_manager_info() to display all details.

class Employee():
    def __init__(self,name,employee_id):
        self.name=name
        self.employee=employee_id

class Company():
    def __init__(self,company_name,location):
        self.company=company_name
        self.location=location


class Manager(Employee,Company):
    
    
    def __init__(self,name,employee_id,company_name,location,department):
        Employee.__init__(self,name,employee_id)
        Company.__init__(self,company_name,location)
        self.department=department


    def show_manager_info(self):
        
        print(f"name:{self.name}\n employee_id:{self.employee}\n company:{self.company}\n location:{self.location}\ndepartment:{self.department}")


ob=Manager("jhabilal",212121,"XYZ","Pokhara","IT")
ob.show_manager_info()
