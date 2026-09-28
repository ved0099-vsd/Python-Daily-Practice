class Base:
    def __init__(self):
        print("inside base constructor")

class Derived(Base):
    def __init__(self):
        print("inside derived constructor")

bobj = Base()