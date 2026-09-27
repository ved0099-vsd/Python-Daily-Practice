class Demo:
    #Class Variables
    Value1 = 10
    Value2 = 98

    def __init__(self):
        self.No1 = 34
        self.No2 = 65

    #Instance Method
    def fun(self):
        print("Inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)

#Object creation
dobj = Demo()
dobj.fun()