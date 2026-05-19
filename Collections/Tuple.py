tuple2=(1,2,3,4,5)
# Print
print(tuple)

# Accessing the value

print(tuple2[0])
print(tuple2[2:4])
print(tuple2[-3:-1])

# Access all values

for i in tuple2:
    print(i)

#  Modify the value - no direct method

list1=list(tuple2)
list1.append(6)
list1.insert(4,8)
tuple1=tuple(list1)
print(tuple1)

# Remove the Value - no direct method

list2=list(tuple1)
list2.remove(8)
tuple3=tuple(list2)
print(tuple3)

# Modify the Value - no direct method

list4=list(tuple1)
list4[0]=11
tuple4=tuple(list4)
print(tuple4)

# Lenght of tuple

print(len(tuple4))

# copy the tuple

tuple5=tuple2
print(tuple5)

# Join the Tuple

tuple6=tuple2+tuple4
print(tuple6)

# Comparison
tuple2=(1,2,3,4,5)
tuple7=(1,2,3,4,5)

if tuple2==tuple7:
    print("Tuple 2 equal")



