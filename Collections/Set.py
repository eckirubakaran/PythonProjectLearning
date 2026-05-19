set={"Banana", "Cherry","Apple"}
# Access all elements
for i in set:
    print(i)
# Values check
print("Cherry"in set)
# Add a Values
set.add("Orange")
set.update(["Grapes","Melon"])

print(set)
# Remove the values
set.remove("Grapes")
print(set)
set.discard("Grapes")

# Join the set

set1={1,2,3}
set2={4,5,6}

print(set1.union(set2))
print(set1.update(set2))


