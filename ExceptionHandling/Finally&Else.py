try:
    print(10/2)
except ZeroDivisionError:
    print("Division by Zero")
except:
    print("Division1 by Zero")
else:
    print("No Error")
finally:
    print("Finally Statement")
