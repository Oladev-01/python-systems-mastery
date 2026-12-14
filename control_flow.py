# if, elif and else
users = ["John", "Blessing", "Mary", "Tiana"]
if "John" in users:
    print("John is a user")
elif "Gloria" in users:
    print("Gloria is a user")
elif "Blessing" in users:
    print("Blessing is a user")
else:
    print("No user detected")
# in the above example, only the first block will be executed as it is the first truthy expression

# loops - for loop
for x in users:
    print(x, len(x))


# break, continue
print("------------------------")

for n in range(2, 11):
    for x in range(2, n):
        if n % x == 0:
            print(f"{n} equals {x} * {n // x}")
            break

print("------------------------")

for n in range(2, 10):
    if n % 2 == 0:
        print("found an even number", n)
        continue
    print("found an odd number", n)

# adding an else block in a loop
print("------------------------")
for n in range(2, 10):
    for x in range(2, n):
        if n % x == 0:
            print(n, 'equals', x, "*", n // x)
            break
    else:
        print("found a prime number", n)

# next control flow is match
print("------------------------")

# from enum import Enum
# class Color(Enum):
#     RED = 'red'
#     GREEN = 'green'
#     BLUE = 'blue'

# color = Color(input("enter your choice: 'red', 'green' or 'blue: "))
# match color:
#     case Color.RED:
#         print("i see red")
#     case Color.GREEN:
#         print("i see green")
#     case Color.BLUE:
#         print("i see blue")

# list comprehension
raw_tags = ["  Python  ", "GO", "Java  ", "  Rust"]
clean_tag = [tag.strip().lower() for tag in raw_tags if tag.strip()]
print(clean_tag)

# set comprehension
print("------------------------")
apis = ["api1/v1/path", "api2/v1/path", "ap3/v1/path", "api1/v1/path", "api2/v1/path"]
api_string = {api.split("/")[0] for api in apis}
print(api_string)

# dict comprehensions
print("------------------------")
tag_db = {w: len(w) for w in clean_tag}
print(tag_db)

print("------------------------")
keys = ["host", "port", "env"]
vals = ["127.0.0.1", 8080, "prod"]

config = {k:v for k, v in zip(keys, vals)}
print(config)

# comprehensions with if/else
print("------------------------")
num = [x for x in [-1, 2, 0, 5, -8, 10] if x > 0]
print(num)

num = ["even" if x % 2 == 0 else "odd" for x in [2, 1, 3, 4, 5, 7, 9, 10]]
print(num)

# nested loop in comprehensions
print("------------------------")
matrix = [[1, 2], [3, 4], [5, 6]]
flattened = [val for row in matrix for val in row]
print(flattened)