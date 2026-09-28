class Demo:
    Value1 = 65
    Value2 = 78

    def __init__(self):
        self.No1 = 76
        self.No2 = 54

obj1 = Demo()
obj2 = Demo()

obj1.No1 = 9

print(obj1.No1)
print(obj2.No2)

Demo.Value1 = 0

print(Demo.Value1)