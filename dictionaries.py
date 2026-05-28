dic = {3143 : "Adarsh Kumar",1234 : " Xlk",2356 : "xyz",9875 : "abc"}
# print(dic[2356])

# print(dic)
# print(dic.keys())

# for key in dic.keys():
#     print(dic[key])

# print(dic.get(3142)) # will raise none if key is not present
# print(dic[3143]) # will raise  key error if key is not present
# print(dic.values( ))

for key in dic.keys():
    print(f"the value corresponding to {key} is {dic[key]}")
print(dic.items())
print("\n")

for key,value in dic.items():
    print(f"the value corresponding to {key} is given by {value}")