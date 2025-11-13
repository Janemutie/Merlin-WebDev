## Define a class using the 'class' keyword
##It is a codeblock

class Dog:
    #Initializer -> define its attributes needed for the objects
    #__init__ = function -> This allows initialization of the class attributes
    #Takes a mandatory called self
    #The other attributes can be the attributes needed
    def __init__(self, name , age , breed):
        self.name = name
        self.age = age
        self.breed = breed

    ##Object methods-> Always pass in self as part of the parameters
    #bark()
    def bark(self):
        #print(f"{self.name} say woof!")
        return f"{self.name} say woof!"

## Creating objects from class
#Variable for referencing the object created
#Make a call to the attribute or method to  access
dog1 = Dog("buddy",3,"Chihuahua")
dog2 = Dog("rex",4,"German Shepherd")

#To access the attributes simply use the .notation objectname.attributename
#To access the methods simply use the .notation objectname.methodname()
print(f"{dog1.name} is a {dog1.breed} and it's {dog1.age} year's old")
print(dog1.bark())

