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

#Dataclasses
from dataclasses import dataclass

@dataclass
class DataClassCard:
    rank: str
    suit: str


from dataclasses import make_dataclass

#MakeDataClassCard = make_dataclass("Orders", [("id", int), ("status", str = "PENDING"), ("amount", float)])

#Default values
@dataclass
class Order:
    id: int
    amount: float
    status: str = "PENDING"

a = Order(1, 100.0)
print(a)

#field(default_factory=list)
from dataclasses import dataclass, field

@dataclass
class OrderBatch:
    orders: list = field(default_factory=list)

b1 = OrderBatch()
b1.orders.append(1)
b1.orders.append("Rahul")
print(b1.orders)

#Frozen dataclass
from dataclasses import FrozenInstanceError
@dataclass(frozen=True)
class Order:
    id: int
    status: str
    amount: float

o = Order(1, "SUCCESS", 120)
try:
    o.amount = 999   # FrozenInstanceError
except FrozenInstanceError as e:
    print(f"Error: {e}")