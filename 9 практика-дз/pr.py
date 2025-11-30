class A:
    def __init__(self, mode):
        print(f"Запуск = {mode}")

class B(A):
    def __init__(self):
        A.__init__(self, mode="read")
        print("B init")

class C(A):
    def __init__(self):
        A.__init__(self, mode="write")
        print("C init")

class D(B, C):
    def __init__(self):
        # super().__init__()
        B.__init__(self)   # A init — read
        C.__init__(self)   # A init — write
        print("D init")

a = D()