"""TP7 - Partie 2: calculate() avec controle des types, et isinstance() (livre p.92-93).

Lancer :  py workshop7/part2_isinstance.py
"""


# ----------------------------------------------------------------------
# calculate du livre (entiers seulement)
# ----------------------------------------------------------------------
def calculate_book(x, y, op='sum'):
    if not (isinstance(x, int) and isinstance(y, int)):
        print(f'Invalid Types of Arguments - x:{type(x)}, y:{type(y)}')
        raise TypeError('Incompatible types of arguments, must be integers')
    if op == 'diff':
        return x - y
    if op == 'mult':
        return x * y
    # default is sum
    return x + y


# ----------------------------------------------------------------------
# Question: ameliorer calculate pour accepter les entiers ET les reels
# ----------------------------------------------------------------------
def calculate(x, y, op='sum'):
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        print(f'Invalid Types of Arguments - x:{type(x)}, y:{type(y)}')
        raise TypeError('Incompatible types of arguments, must be integers or real numbers')
    if op == 'diff':
        return x - y
    if op == 'mult':
        return x * y
    # default is sum
    return x + y


def demo_calculate():
    print("calculate_book(3, 4)        :", calculate_book(3, 4))
    try:
        calculate_book(3, 4.5)
    except TypeError as err:
        print("calculate_book(3, 4.5)      : TypeError ->", err)
    print("calculate(3, 4.5)           :", calculate(3, 4.5))
    print("calculate(2.5, 4, 'mult')   :", calculate(2.5, 4, 'mult'))
    print("calculate(10, 2.5, 'diff')  :", calculate(10, 2.5, 'diff'))
    try:
        calculate('3', 4)
    except TypeError as err:
        print("calculate('3', 4)           : TypeError ->", err)


# ----------------------------------------------------------------------
# isinstance()
# ----------------------------------------------------------------------
def demo_isinstance():
    int_1 = 7
    str_1 = "Learn Python"
    list_1 = [2, 4, 6]          # le livre definit list_3 mais utilise list_1

    print("Is int_1 an integer? " + str(isinstance(int_1, int)))
    print("Is int_1 a string? " + str(isinstance(int_1, str)))
    print("Is str_1 a string? " + str(isinstance(str_1, str)))
    print("Is list_1 an integer? " + str(isinstance(list_1, int)))
    print("Is list_1 a list? " + str(isinstance(list_1, list)))

    # test if its types is in a list
    print("Is int_1 integer or list or string? "
          + str(isinstance(int_1, (list, str, int))))
    print("Is list_1 string or tuple? "
          + str(isinstance(list_1, (str, tuple))))


def demo_isinstance_class():
    class Test1:
        a = 6

    testInstance = Test1()

    print(isinstance(testInstance, Test1))
    print(isinstance(testInstance, (list, tuple)))
    print(isinstance(testInstance, (list, tuple, Test1)))


if __name__ == "__main__":
    print("--- calculate ---")
    demo_calculate()
    print("--- isinstance ---")
    demo_isinstance()
    print("--- isinstance avec une classe ---")
    demo_isinstance_class()
