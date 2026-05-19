class A:
    a,b,c=10,20,30
    def display(self):
        print(self.a,self.b,self.c)

    def display2(self):
        print(self.c - self.a)

class B(A):
    a,b=50,40
    def display3(self):
        print(self.a,self.b)

class C(A):
    k,g=59,49
    def display4(self):
        print(self.k,self.g)


obj=C()

obj.display()
obj.display2()
obj.display4()

obj=B()
obj.display()
obj.display2()
obj.display3()
