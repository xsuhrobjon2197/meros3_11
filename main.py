class Simple :
    def imfo_jon(self):
        print(f"Simple info")
        

class MyClass:
    def __init__(self, x, y):
        self.__x = x
        self.__y = y
        
    def method_1(self, obj):
        if hasattr(obj, 'info'):
            obj.info()
        else:
            print("nu objectda info method yo'q")
            
obj = MyClass(40, 30)

s = Simple()
obj.method_1(s)
