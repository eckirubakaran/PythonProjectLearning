class Myclass:
    # instance methods
    def add(self,a,b):
        print(a+b)

# Static Methods
@staticmethod

def sub(a,b):
    print(a-b)

obj=Myclass()

obj.add(10,20)
sub(10,20)

# Local varibales

def add():

    a=10
    b=20
    print(a+b)

add()

# Global varibales

x,y=30,40

def pri():
    print(x,y)

pri()

# class variables

class myclass:

    k,g=20,40

    def add(self):
        print(self.k+self.g)

obj=myclass()
obj.add()