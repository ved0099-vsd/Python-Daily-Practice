#call the Base class constructor from the Derived class.

class Base:
    def __init__(self):
        print("Inside base constructor")

class Derived(Base):
    def __init__(self):
        super().__init__() #= Call the parent class constructor.
        print("inside derived constructor")

dobj = Derived()

#dobj = Derived()
#       ↓
#Derived constructor
#       ↓
#super().__init__()
#       ↓
#Base constructor
#       ↓
#"inside base constructor"
#       ↓
#back to Derived constructor
#       ↓
#"inside derived constructor"