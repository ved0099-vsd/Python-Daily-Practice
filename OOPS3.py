class Demo:
#    Instance Method
#      ↓
#     self
#      ↓
#Object-specific data

#Class Method
#      ↓
#      cls
#      ↓
#Class-specific data
#-------------------------------------------------------   
 
    #Class Variables
    Value1 = 45
    Value2 = 87

    def __init__(self):
        self.No1 = 90
        self.No2 = 32

    #Istance method
    def fun(self):
        print("Inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)

    @classmethod
#The @classmethod tells Python: This method belongs to the class, not a particular object.
    def gun(cls):
#cls represents the class itself.
        print("inside class method named as gun")
        #print Demo.No1 -----not allowed
        #print Demo.No1 -----not allowed

        print(Demo.Value1)
        print(Demo.Value2)

#call without object
Demo.gun()