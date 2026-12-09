"""TP7 - Partie 1: fonction type() (livre p.92).

On execute les scripts du livre et on note les resultats.
Lancer :  py workshop7/part1_type.py
"""


def script_1():
    a = 12
    b = 13.57
    c = True
    d = 12 + 3j

    print(type(a))
    print(type(b))
    print(type(c))
    print(type(d))


def script_2():
    mystr = 'Salam Alykom!'
    mylist = [1, 2, 3, 4, 5, 6, 7]
    mytuple = (80, 'TD', 15, 'Cours')

    print(type(mystr))
    print(type(mylist))
    print(type(mytuple))


def script_3():
    my_tuple = (10, 'Hello', 45, 'Hi')
    my_dict = {1: 'One', 2: 'Two', 3: 'Three'}

    if type(my_tuple) is not type(my_dict):
        print("Both variables have different object types.")
    else:
        print("Same Object type")


def script_4():
    """type() cree un type dynamiquement: type(nom, bases, attributs)."""
    a = type('Test', (object, ), dict(x='Hello', y=10, z='World'))

    print(type(a))
    print(vars(a))


if __name__ == "__main__":
    for script in (script_1, script_2, script_3, script_4):
        print("---", script.__name__, "---")
        script()
