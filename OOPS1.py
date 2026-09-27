class Demo:
    #Class variables + Instance variables + Constructor + Instance method + accessing both through self.
    
    #Class Variables
    Value1 = 10
    Value2 = 20

    def __init__(self):
        self.No1 = 11
        self.No2 = 21

    #Instance Method
    def fun(self):
        print("Inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(self.Value1)
        print(self.Value2)

dobj = Demo()
dobj.fun()   #calls the instance method.