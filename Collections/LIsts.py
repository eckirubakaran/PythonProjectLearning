myList=["hello",30,59,"World",45.73]

# Print the List
print(myList)
# Types
print(type(myList))

# Accessing through index
print(myList[3])
# Access through Slicing
print(myList[0:4])
print(myList[-5:-3])

# Modify the Values in List

print(f"Before Modifying: {myList}" )
myList[3]="Python"
print(f"After Modifying: {myList}" )

# Access all values

for i in myList:
    print(i)

# Check value in list

if "Python" in myList:
    print("Python is in the list")

#Lenght of the list

print(len(myList))

# append and insert

list=[1,2,3,4,5,6]
list.append(7)
list.insert(2,8)
print(list)

# remove the values
list.remove(8)
print(list)

# remove by pop

list.pop(0)
list.pop()
print(list)

# copy the list

list1=["hello", "World" , "java", "Pyhton"]
list2=list1
print(list2)

# join the list

list1=["hello", "World" , "java", "Pyhton"]
list2=["A", "ld" , "JPMC", "PNC"]

list3=list1+list2
print(list3)

list1.extend(list2)
print(list1)

for i in list2:
    list1.append(i)
print(list1)

