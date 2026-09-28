class Demo:
    #Class Variables
    Value1 = 23
    Value2 = 78

    def __init__(self):
        self.No1 = 89
        self.No2 = 32

    #Instance method
    def fun(self):
        print("Inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)

    @classmethod
    def gun(cls):
        print("inside instance method names as gun")
        #print Demo.No1 -----not allowed
        #print Demo.No2 -----not allowed

        print(Demo.Value1)
        print(Demo.Value2)

#Call with object
dobj = Demo()
dobj.gun()

#Instance method:
#def fun(self)
#    ↓
#called using object
#    ↓
#dobj.fun()
#    ↓
#self = dobj

#Class method:
#@classmethod
#def gun(cls)
#    ↓
#can be called using class OR object
#    ↓
#Demo.gun()
#or
#dobj.gun()
#    ↓
#cls = Demo