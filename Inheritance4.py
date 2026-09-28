#demonstrating inheritance of a method along with the constructor.

class Base:
    def __init__(self):
        print("Inside base constructor")

    def fun(self):
        print("inside base fun")

class Derived(Base):
    def __init__(self):
        super().__init__() #calls the Base constructor.
        print("inside derived constructor")

dobj = Derived()
dobj.fun()  

#Inheritance allows the child class to reuse the parent's methods.

#Base
# ├── __init__()
# └── fun()
#       ↑
#       │ inherited
#       │
#Derived
# └── __init__()

#Derived has its own constructor, but it inherits fun() from Base.