class Demo:
    Value1 = 34
    Value2 = 76

    def __init__(self):
        self.No1 = 54
        self.No2 = 89

obj1 = Demo()
obj2 = Demo()

obj1.No1 = 0      #this changes only obj1's instance variable.

print(obj1.No1)
print(obj2.No2)

Demo.Value1 = 0   #Value1 belongs to the class, not individually to obj1 or obj2.

print(Demo.Value1)

#self.No1 → separate for every object

#Demo.Value1 → belongs to the class and is shared by objects that don't have their own Value1.

#Instance Variable
#        ↓
#obj1.No1 = 0
#        ↓
#Only obj1 changes
#-------------------------
#Class Variable
#        ↓
#Demo.Value1 = 0
#        ↓
#The class variable changes