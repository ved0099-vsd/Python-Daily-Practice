class Demo:
    Value1 = 67
    Value2 = 87

    def __init__(self):
        self.No1 = 32
        self.No2 = 67

    def fun(self):
        print("Inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)

    @classmethod
    def gun(cls):
        print("Inside class method named as gun")

        print(cls.Value1)
        print(cls.Value2)

dobj = Demo()
dobj.gun()