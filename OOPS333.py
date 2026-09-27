class Demo:
    #Class Variables
    Value1 = 43
    Value2 = 87

    def __init__(self):
        self.No1 = 87
        self.No2 = 21

    #Instance Method
    def fun(self):
        print("inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)
    @classmethod
    def gun(cls):
        print("Inside instance method named as gun")
        #print Demo.No1 -------not allowed
        #print Demo.No2 --------not allowed

        print(Demo.Value1)
        print(Demo.Value2)

#Call without object

Demo.gun()