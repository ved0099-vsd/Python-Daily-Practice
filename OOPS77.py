class Demo:
    #Class Variables
    Value1 = 98
    Value2 = 54

    def __init__(self):
        self.No1 = 76
        self.No2 = 59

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
        print("inside static method named as sun")
        print(Demo.Value1)
        print(Demo.Value2)

Demo.sun()