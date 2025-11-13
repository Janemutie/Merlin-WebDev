# age = input("Enter your age ")
# name = input("Enter your name ")
# if int(age) > 18:
#     print(f"{name} can enter and receive a drink!")
# elif int(age) >= 16 and int(age) <=18:
#     print(f"{name} can enter but receives a juice pack!")
# elif int(age) < 16:
#     print(f"{name} cannot enter the club!")

# example = (input("day number"))
# day = int(example)
# day = 6 
# match day:
#     case 1:
#         print("Monday")
#     case 2:
#         print("Tuesday")
#     case 3:
#         print("Wednesday")
#     case 4:  
#         print("Thursday")
#     case 5 | 6 | 7:
#         print("Weekend!!")                      
#     case _:
#         print("Invalid day number")

#i = 0
# while i < 6 :
#     if i == 4 :
#         break
#     print (i)
#     i += 1


# squares = []
# for x in range(5):
#     squares.append(x)
# print(squares)

# squares = [i * i for i in range(5)]
# print(f"squares list comprehension {squares}")
      
# #Traditional loop
# t_squares=[]
# for i in range(5):
#     multiples = i * i
#     t_squares.append(multiples)
# print(f"Traditional loop returning a list {t_squares}")


# Functions
#def functionname(parameter,parameter):
#A function has a maximum of 6 parameters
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

def multiplication(a = 10,b = 20):
    return a * b

print(add(10,20))
print(multiplication())