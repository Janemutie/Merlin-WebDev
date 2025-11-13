Commenting multiple lines of code = ctrl + / 

### Type casting 
Changing a variable value from one data type to another i.e from string to integer and vice versa
Wrap the value inside the data type method

x = str("Hello World")	str	
x = int(20)	int	
x = float(20.5)	float	
x = list(("apple", "banana", "cherry"))	list	
x = tuple(("apple", "banana", "cherry"))	tuple	
x = dict(name="John", age=36)	dict	
x = set(("apple", "banana", "cherry"))

### Example

age = input("Enter your age ")
name = input("Enter your name ")
if int(age) > 18:
    print(f"{name} can enter and receive a drink!")
elif int(age) >= 16 and int(age) <=18:
    print(f"{name} can enter but receives a juice pack!")
elif int(age) < 16:
    print(f"{name} cannot enter the club!")

squares = []
for x in range(5):
    squares.append(x)
print(squares)

squares = [i * i for i in range(5)]
print(f"squares list comprehension {squares}")
      
#Traditional loop
t_squares=[]
for i in range(5):
    multiples = i * i
    t_squares.append(multiples)
print(f"Traditional loop returning a list {t_squares}")

# Functions
# def functionname(parameter,parameter):
# A function has a maximum of 6 parameters
#   return symbolizes an end to the function/specifies the return value of the function
#You have to call the function so as to execute it i.e print(functionname())
#Pass can be used in all code blocks to symbolize the codeblocks as void
def greetingname():
    greeting = "This is the sum of the two numbers:"
    return greeting

def add(a,b):
    result = greetingname()
    sum = a + b
    return f"{result} {sum}"


print(add(10,20))

### OBJECT ORIENTED PROGRAMMING(OOP)
This is organising code around objects
objects = single entities that have -> attributes : data
                                        methods : actions,independent actionsmactions that affect the data
## Building Blocks of OOP
Class : Blueprint
Object -> Instance of the class
i.e dog class
        attributes-> name,breed,age
        objects-> Rex,German shepherd,2 years

#Python treates everythng as an object

## FOUR PILLARS OF OOP
1.Encapsulation ->  bundle data and methods in one place(class)
-keep related things together
-keeps data safe and ensures no mix data / behaviour relative to the domain
2.Abstraction -> Hiding complex details and only showing the important stuff
-simple methods that hide complex processes
3.Inheritance -> allows one class to use attributes and methods of another
-reuse code
4.Polymorphism -> different objects can respond to the same method in different ways

## DOMAIN EXAMPlE : RETAIL SYSTEM
-Customers- data and methods sets that are required to represent this domain as code
-Products- data and methods sets that are required to represent this domain as code
-Orders- data and methods sets that are required to represent this domain as code
-Payments- data and methods sets that are required to represent this domain as code

## Object relationships : The relationship to be established using objects
## a. One to one relationship = object to object
## b. One to many relationship = object to multiple multiple objects
## c. Many to many relationship = many objects to many objects

1.Association (general uses or knows relationships:: ) -> one object refers to another
2.Aggregation -> One object contains another but both can exist independently
3.Composition -> One object owns the other - No independent entity
4.Inheritance -> same as OOP



