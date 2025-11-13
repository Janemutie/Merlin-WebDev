class Animal:  #Parent class
    def __init__(self, name , breed):
        self.name = name,
        self.breed = breed,

    def speak(self, sound):
        return f"{sound}"
    
#Classes defined using nameofClass() -> class is observing inheritance
class Lion(Animal): #Sub classes
    #Use 'super' keyword to add extra attributes that are not part of the inheritance
    def __init__(self, name, breed, age):
        super().__init__(name, breed)
        self.age = age

    def eat(self):
        return f"{self.name} eats Meat"
    
class Cub(Lion):
    def __init__(self, name, breed, age, dob):
        super().__init__(name, breed, age)
        self.dob = dob
    
class Cat(Animal):  #Sub Classes
    def eat(self):
        return f"{self.name} eats Meats and drinks Milk!!"
    
    #Method overriding - define the method same way but give a different action
    def speak(self,sound):
        return f"{self.name} makes a {sound} sound"
    
lion = Lion("Simba", "BreedA",10)
cat = Cat("Moon", "CatX")
print(f"{lion.eat()} and makes the sound {lion.speak('roars')} and is {lion.age} years old")
print(lion.speak("Roar"))  #Polymorphism
print(cat.speak("Meows!!"))

##Classes can inherit from multiple parent class ; simply seprate with a ,
#Method resolution order :Simply observes priority to the class on the left

class A:
    def greet(self):
        return "Hello from A"

class B:
    def greet(self):
        return "Hello from B" 

class C(B,A):
    pass

object_c = C()
print(object_c.greet())