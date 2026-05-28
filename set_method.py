s1 = {1,3,5,7}
s2 = {2,4,6,8}
s3 = {1,2,3,4}
s4 = {4,5,6}

# print(s1.union(s2))
# print(s1,s2)

# print("\n")

# s3.update(s4)
# print(s3,s4)

# print("\n")

# s4 = s1.intersection(s4)
# print(s4)
# s1.intersection_update(s2)
# print(s2)

# s5 = s1.symmetric_difference(s3)
# print(s5)
# s6 = s1.difference(s3)
# print(s6)

# print(s1.isdisjoint(s2))
# print(s1.issubset(s3))
# print(s3.issuperset(s4))

s1.add(9)
print(s1)
s1.remove(1)
print(s1)
# s1.remove(1) # give error for elt not in set
s1.discard(1) # wouldn't give error 
print(s1)
print(s1.pop()) # remove a random elt
print(s1)
# del s1# will raise error as s1 is being removed
s1.clear() #remove all items from set
print(s1) 