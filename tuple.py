# creating an empty tuple
mytuple = ()
print(mytuple)

# creating tuples using literals
mytuple = (2, 3, "string")
print(mytuple)
mytuple = (1,)
print(mytuple)
mytuple = ((1, 2, 4),)
print(mytuple)
mytuple = 3, 4, "new"
print(mytuple)


# creating a tuple from list
print(tuple([2, 3, 5]))

# tuple indexing
print(mytuple[0])

# confirming the immutability of tuple
#mytuple[0] = 4
# this should give me eTypeError

# length of a tuple
print(len(mytuple))

# getting tuple type
print(type(mytuple))

# using the tuple class to construct a tuple
print(tuple((1, 2, 3)))

# negative indexing
print(mytuple[-1])

# range indexing
print(mytuple[:2])

# check for an item in tuple
print(3 in mytuple)

# unpacking a tuple
fruits = ("apple", "banana", "orange")
(green, yellow, blue) = fruits
print(green, yellow, blue)

# using asterisk to assign values to a variable as a list
(green, *red) = fruits
print(green, red)

# count of a value in a tuple
newtuple = 2, 2, 4, 5, 5, 7
print(newtuple.count(5))

# index of a value in a tuple, returns the idx of the first occurrene
print(newtuple.index(5))
