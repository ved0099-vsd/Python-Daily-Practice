class Demo:
    Value1 = 90
    Value2 = 78

    def __init__(self):
        self.No1 = 98
        self.No2 = 54

obj1 = Demo()
obj2 = Demo()

obj1.No1 = 65

print(obj1.No1)
print(obj2.No2)

Demo.Value1 = 324

print(Demo.Value1)