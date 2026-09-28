class Demo:
    Value1 = 56
    Value2 = 87

    def __init__(self):
        self.No1 = 78
        self.No2 = 90

    def fun(self):
        print("Inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)

    @classmethod
    def gun(cls):
        print("inside class method named as gun")

        print(cls.Value1)
        print(cls.Value2)

    @staticmethod
    def sun():
        print("Inside static method named as sun")
        print(Demo.Value1)
        print(Demo.Value2)

Demo.sun()