class Demo:
    Value1 = 65
    Value2 = 43

    def __init__(self):
        self.No1 = 87
        self.No2 = 52

    def fun(self):
        print("Inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)

    @classmethod
    def gun(cls):
        print("Inside classmethod named as gun")
        print(Demo.Value1)
        print(Demo.Value2)

dobj = Demo()
dobj.gun()