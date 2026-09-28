class Demo:
    def __init__(self,A):
        self.No = A

    def __add__(self, other):
        return self.No + other.No

    def __sub__(self, other):
        return self.No - other.No

    def __mul__(self, other):
        return self.No * other.No

    def __truediv__(self, other):
        return self.No / other.No

obj1 = Demo(20)
obj2 = Demo(999)

print(obj1 + obj2)
print(obj1 - obj2)
print(obj1 * obj2)
print(obj1 / obj2)