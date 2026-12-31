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

#Hints
name: str = "Rahul"
count: int = 3
price: float = 99.5
active: bool = True
ids: list[int] = [1, 2, 3]
tags: list[str] = ["a", "b"]
counts: dict[str, int] = {"SUCCESS": 2, "FAILED": 2}
point: tuple[float, float] = (19.5, 73.5)
unique: set[int] = {1, 2, 3}

print("Example of Hints in Python :")

def add(a: int, b: int) -> int:
    return a + b
print("Addition :",add(8,15))


#Exercise
import json
from dataclasses import dataclass, field
@dataclass
class Ord:
    id: int
    status: str
    amount: float

@dataclass
class OrdBatch:
    orders: list[Ord] = field(default_factory=list)

    def failed(self) -> list[Ord]:
        return [o for o in self.orders if o.status == "FAILED"]

    def total_successful(self) -> float:
        return sum(o.amount for o in self.orders if o.status == "SUCCESS")

    def count_by_status(self) -> dict[str, int]:
        counts: dict[str, int] = {}
        for o in self.orders:
            counts[o.status] = counts.get(o.status, 0) + 1
        return counts

def load_orders(path: str) -> tuple[list[Ord], list[tuple[int | None, str]]]:
    try:
        with open(path, mode="r", encoding="utf-8") as read_file:
            data = json.load(read_file)
    except FileNotFoundError:
        raise FileNotFoundError(f"Orders file not found: {path}") from None
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {path}: {e}")

    valid: list[Ord] = []
    skipped: list[tuple[int | None, str]] = []
    for order in data:
        missing = [k for k in ("id", "status", "amount") if k not in order]
        if missing:
            skipped.append((order.get("id"), f"Missing keys: {', '.join(missing)}"))
            continue
        valid.append(Ord(order["id"], order["status"], order["amount"]))
    
    return valid, skipped


from pathlib import Path

BASE_DIR = Path(__file__).parent
valid, skipped = load_orders(str(BASE_DIR / "order.json"))
batch = OrdBatch(valid)

print(f"Loaded: {len(valid)}, Skipped: {len(skipped)}")
for order_id, reason in skipped:
    print(f"  id {order_id}: {reason}")
print("Failed:", batch.failed())
print("Total successful:", batch.total_successful())
print("By status:", batch.count_by_status())