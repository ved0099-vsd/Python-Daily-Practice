#This is Polymorphism — Method Overriding.

class Base:
    def fun(self):
        print("Inside base fun")

class Derived(Base):
    def fun(self):
        print("Inside derived fun")

dobj = Derived()

dobj.fun()

#Base
# └── fun()
#       ↓
#   "inside base fun"
#----------------------------
#       ↑ inherited
#       │
#Derived
# └── fun()   ← overrides Base fun()
#       ↓
#   "inside derived fun"