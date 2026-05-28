tel = {'jack':4098, 'sape': 4139}
# tel['guido'] = 4127 to add new key and value

#print(tel['irv']) # gives error
#print(tel.get('irv')) # prints none

print(list(tel))  # represent all keys

tel['abcd'] = 2345
print(sorted(tel)) # will sort 

square = {x:x**2 for x in (2,4,6)} # another representation method
print(square)

d = dict(jack = 4098 , sape = 4139 , guido = 4127) #another representation
print(d)
print("\n")

for i,v in enumerate(['tic', 'tac', 'toe']): # for indexing
    print(i,v)
    print("\n")

questions = ["name", "quest", "favourite color"]
answers = ["adarsh ", "winning ", " yellow"]

for q,a in zip(questions,answers):
  
    print(f"what is your {q}?  It is {a}.".format(q,a))

#using {}sets instead of []lsit will create random q and a 