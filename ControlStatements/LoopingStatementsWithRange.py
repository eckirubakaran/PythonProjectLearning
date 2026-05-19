print(range(10))
print(range(2,12))

print(list(range(1,15)))
print(list(range(1,15,2)))

print(list(range(10,0,-2)))
print(list(range(-10,1,2)))
print(list(range(-1,-10,-2)))

#  While Loop

i=1

while i<10:
    print(i)
    i=i+1
print("Completed")

i=20
while i>=1:
    print(i)
    i=i-2
print("Completed")

i=-10
while i<1:
    print(i)
    i=i+1
print("Completed")

# For Loop

for i in range(1,10):
    print(i)
print("Completed")

#     Print only even number from 1 to 10
for i in range(2,11,2):
    print(i)
print("Completed")

# in decending order 1 to 10

for i in range(10,0,-1):
    print(i)
