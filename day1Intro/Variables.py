
# Override the Value

x=100
x="Hello"

print(x)

# Printing all the varibales in single statement

a=10;
b="Kiruba"
c="EC"

print(a,b,c)

# Declaring all values in single Line

d,e,f=10,20,30
print(d,e,f)

# declaring same values to all variables

g=h=100;
print(g,h);

# Swapping the Values between the variables

l=10
m=30

l,m=m,l

print(l,m)

# Deleting the Variables

# z=312
#
# print(z)
# del z
# print(z)

# Global varibales

x=100

def add(x,b):
    print(x+b)

add(x,200)

# Local varibales

def add1():

    a=200
    b=1120
    print(a+b)

add1()

# Local varibales to Global

z=200

def conver():
    global z
    z=400
    print(z)
conver()
print(z)

