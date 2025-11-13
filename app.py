print("Jane")
name = "Mutie"
print(name)
student = {
    "name" : "Jane Mutie" ,
    "Age" : 20 ,
    "Class" : "Merlin Class" ,
    "student_id" : 3657
}
print(student)

user_name = input("Enter Username ")
user_number = input("Enter your phone number ")
#print("Your user name is " + user_name + " and your phone number is " + user_number)
print(f"Your user name is {user_name} and your phone number is {user_number}")

user_name = True
print(user_name)

a = int("20")
b = int("10")
c = a + b
print(c)

age = input("Enter your age ")
name = input("Enter your name ")
if int(age) > 18:
    print(f"{name} can enter and receive a drink!")
elif int(age) >= 16 and int(age) <=18:
    print(f"{name} can enter but receives a juice pack!")
elif int(age) < 16:
    print(f"{name} cannot enter the club!")
    

example = "Python"
print(example[3:5])

x = 100
print(isinstance(x,int))


fruits = ["apple","banana","orange",7,True,"apple","orange"]
print(fruits)

print(len(fruits))
print(fruits[4])
print(fruits[2:5])

fruits.append("pear")
print(fruits)

fruits.pop(2)
print(fruits)
fruits[2] = "Cherry"
print(fruits)

x = ["apple","pear"] , "Joseph" , "Jane" , (1,90.09) , False , {
    "fullname" : "JaneMutie" ,
    "Staffid" : 9849
}
print(x[5]["Staffid"])

myfamily = {
    "father" : {
        "name" : "John" ,
        "year" : 1985
    },
    "mother" : {
        "name" : "Jane",
        "year" : 1990 
    }
}
print(myfamily)
mothername = myfamily["mother"]["name"]
print(mothername)
print(f"The mother's name is {mothername}")