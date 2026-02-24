from input import getangle
import taylor

angle = getangle()

print("""
Choose functions (separate by space):
1 - sin
2 - cos
3 - tan
4 - sec
5 - cosec
6 - cot
7 - all
""")

choices = input("Enter choice(s): ").split()

tol = 1e-12


s = taylor.sintay(angle, tol=tol)
c = taylor.costay(angle, tol=tol)

print()

if "1" in choices or "7" in choices:
    print("sin(x) =", s)

if "2" in choices or "7" in choices:
    print("cos(x) =", c)

if "3" in choices or "7" in choices:
    if abs(c) > tol:
        print("tan(x) =", s / c)
    else:
        print("tan(x) is undefined")

if "4" in choices or "7" in choices:
    if abs(c) > tol:
        print("sec(x) =", 1 / c)
    else:
        print("sec(x) is undefined")

if "5" in choices or "7" in choices:
    if abs(s) > tol:
        print("cosec(x) =", 1 / s)
    else:
        print("cosec(x) is undefined")

if "6" in choices or "7" in choices:
    if abs(s) > tol:
        print("cot(x) =", c / s)
    else:
        print("cot(x) is undefined")