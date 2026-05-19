 #Creating

dic={"Name":"Kiruba",
     "Age":24,
     "Role":"tester"
     }
print(dic)

# Access element

print(dic["Age"])

# Using get method

x=dic.get("Name")
print(x)

# Modify the Values
print(f"Before edit: {dic}")
dic["Age"]=25
print(dic)

# Access the key Only

for i in dic:
    print(i)

print(dic.get("Role"))

# Access the values

for i in dic:
    print(dic[i])

for i in dic.values():
    print(i)

# Access both key and values

for x,y in dic.items():
    print(x,y)

# length of dic

print(len(dic))

# Adding the Value

dic["DOB"]=2004
print(dic)

print(len(dic))
# remove the Value

dic.pop("DOB")
print(dic)

# Copy the Dic

dic1=dic
print(dic1)

dic2=dic1.copy()
print(dic2)