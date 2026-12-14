# creating a set
testset = {1, 2, 3, "four"}
print(testset)

testset = set([1, 2, 3, 4, "five"])
print(testset)

# data type of set
print(type(testset))

# checking the uniqueness of set
numbers = [1, 2, 9, 2, 1, 3, 6, 5, 8, 7, 7, 3, 2, 8]
newset = set(numbers)
print(newset)

# ----------- set operations --------------
# starting with UNION
setA = {"goat", "dog", "cat", "fish", "tiger"}
setB = {"dog", "lion", "monkey", "cat", "mouse"}
setC = {1, 2, 3}
setD = {False, True, (1, 2, 3), 4, 3}

setE = setA | setB | setC | setD
print(setE)

# we can also use the union method
setE = setA.union(setB, setC, setD)
print(setE)

# next operation is the INTERSECTION
setE = setA & setB
print(setE)

setF= setC.intersection(setD)
print(setF)

# next operation is the DIFFERENCE
reg_users = {"Bob", "John", "Mary", "Caleb", "Tom"}
checked_in = {"Mary", "John", "Tom"}

absent_users = reg_users - checked_in
print(absent_users)

absent_users = reg_users.difference(checked_in)
print(absent_users)

#next is SYMMETRIC DIFFERENCE
morning_attendees ={"James", "Houston", "Femi", "Tara"}
afternoon_attendees = {"Mary", "John", "Femi", "Dan"}
result = morning_attendees ^ afternoon_attendees
print(result)

print(morning_attendees.symmetric_difference(afternoon_attendees))


# Augmented union - use to update a set in place
checked_in_user = set()
print(id(checked_in_user))

checked_in_user |= set(["Alice", "Mary"])
print(checked_in_user)
print(id(checked_in_user))

checked_in_user.update({"John", "Bob"})
print(checked_in_user)
print(id(checked_in_user))


# Augmented intersection - update the set in place with the intersection of the argument sets
setA = {1, 2, 3, 7, 9}
setB = {1, 3, 4, 5, 9}
setA &= setB
print(setA)

new_setA = {1, 2, 3, 7, 9}
new_setB = {1, 3, 4, 5, 9}
new_setA.intersection_update(new_setB)
print(new_setA)

# Augmented Difference - update a set in place with the difference
setA = {"John", "Alice", "Mary"}
setB = {"Tom", "Alice"}
setA -= setB
print(setA)

new_setA = {"John", "Alice", "Mary"}
new_setB = {"Tom", "Alice"}
new_setA.difference_update(new_setB)
print(new_setA)

# subset
setA = {1, 2, 3, 5}
setB = {1, 2, 3, 4, 5, 6}

print(setA <= setB)
print(setA.issubset(setB))

# proper subset - the two sets must not be identical - <
setA = {1, 2, 3}
setB = {1, 2, 3}
setC = {1, 2, 3, 4}
print(setA < setB)
print(setA < setC)

# superset - >=
setA = {1, 2, 3, 5}
setB = {1, 2, 3, 4, 5, 6}
print(setB >= setA)
print(setB.issuperset(setA))

# proper subset - >
setA = {1, 2, 3}
setB = {1, 2, 3}
setC = {1, 2, 3, 4}
print(setA > setB)
print(setA > setC)

# disjoin set - checking if they have nothing in common
setA = {1, 2, 3, 5}
setB = {1, 2, 3, 4, 5, 6}
print(setA.isdisjoint(setB))

# adding an element to a set
setA.add(10)
print(setA)

# removing an element
setA.remove(10)
print(setA)

# removing an element with discard()
setA.discard(10)
setA.discard(3)
print(setA)

# removing an returning an element with pop()
print(setA.pop())