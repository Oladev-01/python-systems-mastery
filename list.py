# general def of list
fruits1 = ["apple", "banana", "cherry"]
print(fruits1)

# showing list allows duplicate values
fruits2 = ["apple", "cherry", "apple", "apple", "banana"]
print(fruits2)

# to determine the length of the list
print(f"this is the length of fruits 2: {len(fruits2)}")

# list showing different types
listTypes= [1, "two", False, True]
print(listTypes)

# showing what data type does list belong to
print(type(listTypes))

# using the list constructor class to make a list
createlist = list(("apple", 1, False, True, 4, "apple", 3, "six", "seventh"))
print(createlist)

# accessing values in list by index
print(createlist[0],createlist[2])

# negative indexing
print(createlist[-1], createlist[-3])

# print a range of list
print(createlist[2:5])

# showing if you leave the start index, the range will start at 0
print(createlist[:5])

# showing if you leave the end value, the range will print to the end
print(createlist[2:])

# printing neg index range
print(createlist[-4:-1])

# printing from a neg range to the end
print(createlist[-4:])

# checking for an item in a list
print(3 in createlist)
print (6 in createlist)

# changing the value of an item in a list
createlist[4] = 5
print(createlist[4])

# changing the values of items within a range
createlist[2:4] = [True, False]
print(createlist[2:4])

# replacing more than specified
createlist[2:3] = [False, "new item"]
print(createlist)

# replacing less than specified
createlist[1:3] = [2]
print(createlist)

# inserting an item at a specified index
createlist.insert(2, False)
print(createlist)

# adding to the end of the list
createlist.append("last one")
print(createlist[-1])

# extending a list with another list
createlist.extend([8, 9, 10])
print(createlist)

# extending a list by an iterable
createlist.extend(("tuple1", "tuple2"))
createlist.extend({"key1": 1, "key 2": 2})
print(createlist[-1])

# removing an item
createlist.remove(False)
print(createlist)

# remove specified index
createlist.pop(2)
print(createlist)
createlist.pop()
print(createlist)
del createlist[1]
print(createlist)

# deleting the entire list
# del createlist
# print(createlist) - this will print error as the list obj has been
# deleted from memory

# copy of a list
x = createlist
print(x)

# getting the count of a value in a list
print(createlist.count("apple"))

# getting the index of a value in the list, returns the idx of the first
# occurrence of the value
print(createlist.index("apple"))

# reversing the order of a list
createlist.reverse()
print(createlist)

# clearing the list
createlist.clear()
print(createlist)

# practicing sorting on a list
# - first sort ascending by default
newlist = [2, 3, 6, 7, 8, 9]
newlist.sort()
print(newlist)

# - next is sorting by descedning
newlist.sort(reverse=True)
print(newlist)

# - next is sorting by function
def myfunc(e):
    return len(e)

newlist = ["apple", "bat", "orange", "yamal", "dogs"]
newlist.sort(key=myfunc)
print(newlist)

def myfunc(e):
    return e['age']

newlist = [
    {
        "name": "olalekan", "role": "user", "age": 30
    },
    {
        "name": "Bola", "role": "driver", "age": 10
    },
    {
        "name": "Bayo", "role": "user", "age": 16
    },
    {
        "name": "Titi", "role": "driver", "age": 18
    }
]

newlist.sort(reverse=True, key=myfunc)
print(newlist)