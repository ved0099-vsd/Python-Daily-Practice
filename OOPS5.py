class Demo:
    #Class Variables
    Value1 = 34
    Value2 = 23

    def __init__(self):
        self.No1 = 23
        self.No2 = 89

    def fun(self):
        print("inside instance mmethod named fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)

    @classmethod
    def gun(cls):
        print("inside instance method named as gun")
        print(cls.Value1)
        print(cls.Value2)

dobj = Demo()
dobj.gun()