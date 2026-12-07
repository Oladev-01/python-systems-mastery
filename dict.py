user = {
    "name": "olalekan",
    "age": 22,
    "role": "user",
}

print(user)

# length of a dict
print(len(user))

# getting the dict data type
print(type(user))

# using the dict class constructor to generate a dict
newUser = dict(name="John", age=23, role="user")
print(newUser)

# getting an item in a dict using dict[key] method
print(user['age'])
# print(user['time']) - this will raise KeyError

# getting an item in a dict using the dict.get(key) method
print(user.get("age"))
# print(user.get("time")) this will return None instead

# getting a list of all keys in a dictionary
keys = user.keys()
print(keys)

# getting the list of values in a dict
vals = user.values()
print(vals)

# getting the list of items
items = user.items()
print(items)

# checking if a key exists in a dict
print("age" in user)
print("time" in user)

# changing the value of a key
user['age'] = 25
print(user.get('age'))

# updating a dict
user.update({"date": "2026-12-07", "level": 400})
print(user)

# removing an item from a dict using pop()
user.pop("level")
print(user)

# removing an item using popitem() which removes the last inserted item
user.popitem()
print(user)

# removing an item with the del keyword
del(user["age"])
print(user)

# clearing the dict
user.clear()
print(user)

# looping through a dict which returns the keys
for x in newUser:
    print(x)

# looping thru a dict returning its values
for x in newUser.values():
    print(x)

# looping through  both keys and values using .items()
for x, y in newUser.items():
    print(x, y)

# copying a dict
newuserCopy = newUser.copy()
print(newuserCopy)
# or using dict(olddict)
newuserCopy1 = dict(newUser)
print(newuserCopy1)
# or using newcopy = olddict but the changes made in olddict will be made in newcopy
newuserCopy2 = newUser

# testing if changes made to a copy affects the copy
newUser['newkey'] = "newvalue"
print(newuserCopy)
print(newuserCopy1)
print(newuserCopy2) # changes made will reflect here

# creating nested dictionaries
usertable = {
    "row1": {
        "name": "olalekan",
        "age": 21,
        "role": "user"
    },
    "row2": {
        "name": "John",
        "age": 23,
        "role": "seller"
    },
    "row3": {
        "name": "Mary",
        "age": 25,
        "role": "seller"
    }
}
print(usertable)

# getting items in a nested dict
print(usertable["row1"]) # prints all row
print(usertable['row1']['age']) # prints the age of Olalekan

# looping through nested items
for x, y in usertable.items():
    print(f'{x}:{y}')

# setting all keys in a dict with one value
keys = ('key1', 'key2', 'key3')
val = 0
newdict = dict.fromkeys(keys, val)
print(newdict)

# getting the value of the item with the specified key using setdefault()
val = usertable.setdefault('row1', {"name": "Brandon"})
print(val)