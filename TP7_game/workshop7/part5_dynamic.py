"""TP7 - Partie 5: modification dynamique des attributs et des methodes (livre p.95).

Lancer :  py workshop7/part5_dynamic.py
"""


def demo_attributes():
    class A:
        pass

    # Dynamic adding of attribute to class A
    A.x = 1
    a = A()

    # Dynamic adding of attribute to object a
    a.y = 2

    print("Attributes of class A: ", vars(A))
    print("Attributes of instance a: ", vars(a))


def demo_init():
    def init(self):    # the function and argument can have any name
        self.x = 1

    class A:
        pass

    setattr(A, '__init__', init)
    a = A()
    print(a.x)


def demo_code():
    def test():
        return "Test old code"

    print(test())
    test.__code__ = (lambda: "Test new code").__code__
    print(test())


if __name__ == "__main__":
    print("--- attributs ---")
    demo_attributes()
    print("--- __init__ ajoute avec setattr ---")
    demo_init()
    print("--- __code__ ---")
    demo_code()
