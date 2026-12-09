"""TP7 - Partie 3: vars() et dir() (livre p.93-94).

Lancer :  py workshop7/part3_vars_dir.py
"""
import random


# ----------------------------------------------------------------------
# vars()
# ----------------------------------------------------------------------
class Student:
    def __init__(self, name='Leo', age=22, course='MBA', city='Mumbai'):
        self.Name = name
        self.Age = age
        self.Course = course
        self.City = city


def demo_vars():
    obj = Student()
    print('Dictionary output is:', vars(obj))

    obj2 = Student("Samir", 22, "MBB", "Bouira")
    print('Dictionary output is:', vars(obj2))


# ----------------------------------------------------------------------
# dir()
# ----------------------------------------------------------------------
def demo_dir_module():
    print("The random library's contents are as follows::")
    print(dir(random))


def demo_dir_variable():
    """Question: refaire avec une liste, un dict, un float et sans parametre."""
    number = [1, 2, 3]
    print("list  :", dir(number))
    print("dict  :", dir({1: 'One'}))
    print("float :", dir(3.14))


# Le livre ecrit "return self.x" dans __init__ et appelle Student() sans argument :
# cela provoque une erreur. On utilise donc __init__(self, x=None) avec self.x = x.
class Student2():
    def __init__(self, x=None):
        self.x = x


def demo_dir_class():
    att = dir(Student2)
    print(att)


class Student3():
    def __init__(self, x=None):
        self.x = x

    def __dir__(self):
        return [10, 20, 30]


def demo_dir_custom():
    s = Student3()
    att = dir(s)
    print(att)


if __name__ == "__main__":
    print("--- vars ---")
    demo_vars()
    print("--- dir(module) ---")
    demo_dir_module()
    print("--- dir(variable) ---")
    demo_dir_variable()
    print("sans parametre (noms du contexte courant) :", dir())
    print("--- dir(classe) ---")
    demo_dir_class()
    print("--- dir() personnalise ---")
    demo_dir_custom()
