 #Creating with Values and Not Values
name="Kiruba"
name1=str("Karan")

name2=""
name3=str()

# print(name1,name,name2,name3)
# ------------------------------------------------------------------------
# + and * Operators

# print("Hello "+ name)
# print(name*3)
# ------------------------------------------------------------------------

# Slicing [Starting:Ending:Steps]

print(name1[0:4])
print(name1[:4])
print(name1[2:])
print(name1[2:-2])
# --------------------------------------------------------------------------

# max,min and len() - Depends on ASCII Values
print(max(name))
print(min(name))
print(len(name))
# --------------------------------------------------------------------------

# in and not in Operators

print("Kiru" in name)
print("Ki" not in name)
# --------------------------------------------------------------------------

# comparison

print(name==name1)
print(name>=name1)
print(name>name1)
print(name<name1)
print(name!=name1)
# ===========================================================================

# Strip the values

value="    Hello world"

print(value.strip())

# ---------------------------------------------------------------------------
# Upper Case , Lower Case ,Swap Case , Replace

value1="Hello Python"
value2=value1.upper()
value3=value1.lower()


print(value1.upper())
print(value1.lower())
print(value1.swapcase())
print(value1.replace("Python","Java"))

# --------------------------------------------------------------------------------
# Reverse the String
value=input("Enter you values to reverse:")
reverValue=""

for i in value:
    reverValue=i+reverValue
print(reverValue)


value2=input("Enter you values to reverse:")
print(value2[::-1])
