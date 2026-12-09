"""TP7 - Partie 6: __call__() et callable() (livre p.95-96).

Lancer :  py workshop7/part6_call.py
"""


class Product:
    def __init__(self):
        print("Instance Created")

    # Defining __call__ method
    def __call__(self, a, b):
        print(a * b)


def demo_call():
    # Instance created
    ans = Product()

    # __call__ method will be called
    ans(10, 20)


def demo_callable():
    print("Is str callable? ", callable(str))     # str class
    print("Is len callable? ", callable(len))     # len function
    print("Is list callable? ", callable(list))   # list class

    num = 10
    print("Is variable callable? ", callable(num))


def demo_student_without_call():
    class student:
        def greet(self):
            print("Hello there")

    std = student()
    print("Is student class callable? ", callable(student))
    print("Is student.greet() callable? ", callable(std.greet))
    print("Is student instance callable? ", callable(std))


def demo_student_with_call():
    class student:
        def greet(self):
            print("Hello there")

        def __call__(self):
            print("Hello, I am a student.")

    std = student()
    print("Is student instance callable? ", callable(std))
    print(std())


if __name__ == "__main__":
    print("--- __call__ ---")
    demo_call()
    print("--- callable() ---")
    demo_callable()
    print("--- student sans __call__ ---")
    demo_student_without_call()
    print("--- student avec __call__ ---")
    demo_student_with_call()
