class Demo:
    #Class Variables
    Value1 = 29
    Value2 = 65

    def __init__(self):
        self.No1 = 76
        self.No2 = 98

    #Instance Method
    def fun(self):
        print("Inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)

#Object creation

Dobj  = Demo()
Dobj.fun()