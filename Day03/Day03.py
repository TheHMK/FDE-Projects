import json

dog_data = {
  "name": "Frieda",
  "is_dog": True,
  "hobbies": ["eating", "sleeping", "barking",],
  "age": 8,
  "address": {
    "work": None,
    "home": ("Berlin", "Germany",),
  },
  "friends": [
    {
      "name": "Philipp",
      "hobbies": ["eating", "sleeping", "reading",],
    },
    {
      "name": "Mitch",
      "hobbies": ["running", "snacking",],
    },
  ],
}
#Converting to file using "dump" method(Write)
with open("Day03/hello_frieda.json", mode="w", encoding="utf-8") as write_file:
    json.dump(dog_data, write_file, indent=4)

#Converting to string using "dumps" method
data = {"id": 1, "status": "SUCCESS"}
print(data, type(data))
print(json.dumps(data), type(json.dumps(data)))

#Reading the Dict using "loads" method(Read). It will always covert keys to string type
dog_registry = {1: {"name": "Frieda"}, 2 : 3}
dog_json = json.dumps(dog_registry)
print(dog_json, type(dog_json))
dog_json_new = json.loads(dog_json)
print(dog_json_new, type(dog_json_new))
#Reading the external file using "load" method(Read)
with open("Day03/hello_frieda.json", mode="r", encoding="utf-8") as read_file:
    new_data = json.load(read_file)
    print(new_data["name"], type(new_data))

#calling the function from another file
import Day02
print(Day02.addition(3,5))
from Day02 import subtraction
print(subtraction(10, 4))


#Exception Handling
try:
    # code that might fail
    f = open("orders.json")
except FileNotFoundError:
    # runs only if THAT error happened
    print("File is missing")
else:
    # runs only if try had NO error
    print("File opened fine")
finally:
    # runs always, error or not (cleanup)
    print("Done")

#Use "requests" library to make a GET request to the API and print the status code
import requests
response = requests.get("https://api.github.com")
print(response.status_code)   # 200

with open("Day03/order.json", mode="r", encoding="utf-8") as read_file:
    load_orders = json.load(read_file)

print(load_orders)
#try:
#    with open("bad.json", mode="r", encoding="utf-8") as read_file:
#        load_orders = json.load(read_file)
#except FileNotFoundError:
#    raise FileNotFoundError("Orders file not found")
#except json.JSONDecodeError as e:
#    raise ValueError(f"Invalid JSON : {e}")
#else:
#    print("skipping...")
#print(load_orders)

valid, skipped = [], []
for order in load_orders:
    missing = [k for k in ("id", "status", "amount") if k not in order]
    if missing:
        skipped.append(order)
    else:
        valid.append(order)
#printing the valid and skipped orders
print("valid: ", valid)
print("skipped: ", skipped)
#counting the number of valid and skipped orders
print("valid: ", len(valid))
print("skipped: ", len(skipped))