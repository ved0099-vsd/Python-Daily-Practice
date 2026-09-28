class Demo:
    Value1 = 34
    Value2 = 56

    def __init__(self):
        self.No1 = 87
        self.No2 = 90

    def fun(self):
        print("inside instance method named as fun")
        print(self.No1)
        print(self.No2)
        print(Demo.Value1)
        print(Demo.Value2)

    @classmethod
    def gun(cls):
        print("inside class method named as gun")

        print(cls.Value1)
        print(cls.Value2)

    @staticmethod
    def sun():       #A static method does not receive self or cls automatically.
        print("inside static method named as sun")
        print(Demo.Value1)
        print(Demo.Value2)

Demo.sun()

#| Method  | Decorator       | First parameter | Called using |
#| ------- | --------------- | --------------- | ------------ |
#| `fun()` | None            | `self`          | Object       |
#| `gun()` | `@classmethod`  | `cls`           | Class/Object |
#| `sun()` | `@staticmethod` | None            | Class/Object |

#fun()
# ↓
#self
# ↓
#Works with object/instance data


#gun()
# ↓
#cls
# ↓
#Works with class data


#sun()
# ↓
#nothing automatically passed
# ↓
#Independent method
