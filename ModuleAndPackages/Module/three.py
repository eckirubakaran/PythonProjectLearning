 #import functions only
# Approcah 1
import one

one.add(10,30)

# Approcah 2

from two import add1

add1(10,50)

# importing same function from  different module
import one
import two

one.sub(40,30)
two.sub(20,30)

# Importing the class

# Approach 1

import one

obj=one.Calculator()

obj.multiply(6,4,)

# Approach 2

from two import  Calculator

obj1=Calculator()
obj1.multiply1(4,5,)
