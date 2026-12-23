import numpy as np

msg = "Roll a dice!"
print(msg)

print("Rolling the dice...")
print("The result is:", np.random.randint(1, 6))

a = 0
print(a)
a = a + 4
print("a " * a)

squares = []
for square in range(10):
    squares.append({square: square ** 2})
print(squares)