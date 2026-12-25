#OOPS in Python
#Class
class employee:
    species = "Homo Sapien"
    #Methods like .__init__() and .__str__() are called dunder methods
    def __init__(self, name, age):
        self.name = name
        self.age = age
    #str method
    def __str__(self):
        return f"{self.name} is an OIC Developer."
    #repr Method
    def __repr__(self):
        return f"Employee={self.name!r}"
    #Instance Method
    def description(self):
        return f"{self.name} is {self.age} years old." 
    #Instance Method 2
    def speak(self, sound):
        return f"{self.name} says {sound}"

Aprajita = employee("Aprajita", 31)
Rahul = employee("Rahul", 29)

print(Rahul.name,"is a",Rahul.species)
print(Rahul)
print(str(Rahul)) #print(Rahul) and print(str(Rahul)) are equivalent
print(repr(Rahul))
print(Aprajita.description())
print(Aprajita.speak("Aram Karo."))
print(Rahul.speak("Kaam Karo."))

