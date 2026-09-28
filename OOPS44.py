class Demo:
    Value1 = 67
    Value2 = 89

    def __init__(self):
        self.No1 = 11
        self.No2 = 55

    def fun(self):
        print("Inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)

    @classmethod
    def gun(cls):
        print("Inside instance method named as gun")
        print(Demo.Value1)
        print(Demo.Value2)

dobj = Demo()
dobj.gun()