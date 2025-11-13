##One object contains another - but bith exists independently
#One to many = One department has many employees

class Department:
    def __init__(self,name):
        self.name = name
        self.employee = []  #Direct initialization

    def add_employee(self,employee):
        self.employee.append(employee)    #Append adds items to a list

class Employee:
    def __init__(self,name):
        self.name = name

e1 = Employee("Joseph")
e2 = Employee("Jane")

it_department = Department("IT")
it_department.add_employee(e1)
it_department.add_employee(e2)

##emp-employee   for every employee in IT departmen..show me their names
print([emp.name for emp in it_department.employee])

