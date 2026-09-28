from abc import ABC, abstractmethod
#ABC → used to create an abstract class
#abstractmethod → used to create an abstract method

class Base(ABC): #Base inherits from ABC, so it can contain abstract methods.

    @abstractmethod

    def Addition(self,No1,No2):
        pass

class Derived(Base):
    def Addition(self,No1,No2):
        return No1 + No2

dobj = Derived()

Ret = dobj.Addition(12,45)

print("Addition is :",Ret)