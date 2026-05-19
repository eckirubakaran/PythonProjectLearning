 #  Break and Continue are the Keywords in Jumping Statements

 # Break Statements

for i in range(1,7):
    if i==5 :
        break
    print(i)
print("Loop Exited!!!")
# --------------------------------------------------------
for i in range(1,10):
    if i==7  :
        break
    print(i)
print("Loop Exited!!!")
# --------------------------------------------------------
# Continue Statements

for i in range(1,7):
    if i==5 :
        continue
    print(i)
print("Loop Exited!!!")

# -------------------------------

for i in range(1,10):
    if i==5 or i==3 or i==7 :
        continue
    print(i)
print("Loop Exited!!!")



