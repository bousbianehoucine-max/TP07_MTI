"""TP7 - Partie 4: details d'une classe Python (livre p.94-95).

Lancer :  py workshop7/part4_class_details.py
"""


class Data:
    """Data Class"""
    d_id = 10


class SubData(Data):
    """SubData Class"""
    sd_id = 20


if __name__ == "__main__":
    print(Data.__class__)
    print(Data.__bases__)
    print(Data.__dict__)
    print(Data.__doc__)

    print(SubData.__class__)
    print(SubData.__bases__)
    print(SubData.__dict__)
    print(SubData.__doc__)
