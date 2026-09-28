#inheritance where the Derived class gets the Base class method and also has its own method.

class Base:
    def fun(self):
        print("Inside base fun")

class Derived(Base):
    def sun(self):
        print("inside derived sun")

dobj = Derived()

dobj.fun()
dobj.sun()

#        Base
#         │
#         │ inherits
#         ↓
#      Derived
#       /    \
#      /      \
#   fun()    sun()
#  (Base)  (Derived)

#A Derived class can use the methods it defines itself + the methods inherited from its Base class.