class Demo:
    #Class Variables
    Value1 = 39
    Value2 = 76

    def __init__(self):
        self.No1 = 45
        self.No2 = 98

    #Instance Method
    def fun(self):
        print("Inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)

    @classmethod
    def gun(cls):
        print("inside instance method named as gun")
        #print Demo.No1 -----------not allowed
        #print Demo.No2 -----------not allowed

        print(Demo.Value1)
        print(Demo.Value2)

#call without object

Demo.gun()