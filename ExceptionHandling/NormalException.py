def NegativeCheck(num):
      if num<0:
         raise ValueError("Your Number is Negative")

try:
    NegativeCheck(-3)
except Exception as e:
    print(e)





