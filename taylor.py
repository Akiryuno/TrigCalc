import math as mt

def sintay(x, tol=1e-12, max_iter=50):
    x = x % (2 * mt.pi)
    if x > mt.pi:
        x -= 2 * mt.pi

    term = x
    result = x
    n = 1

    while abs(term) > tol and n < max_iter:
        term *= -x * x / ((2*n) * (2*n + 1))
        result += term
        n += 1

    return result

def costay(x, tol=1e-12, max_iter=50):
    x = x % (2 * mt.pi)
    if x > mt.pi:
        x -= 2 * mt.pi

    term = 1.0
    result = 1.0
    n = 1

    while abs(term) > tol and n < max_iter:
        term *= -x * x / ((2*n - 1) * (2*n))
        result += term
        n += 1

    return result

def tantay(x,terms = 10):
    s = sintay(x,terms)
    c = costay(x,terms)

    if abs(c) <1e-12:
        raise ValueError("tan is undefined")
    
    return s/c

def sectay(x, terms = 10):
    c = costay(x,terms)
    if abs(c) <1e-12:
        raise ValueError("sec is undefined")
    
    return 1/c

def cosectay(x, terms=10):
    s = sintay(x,terms)
    if abs(s) <1e-12:
        raise ValueError("cosec is undefined")
    
def cottay(x, terms=10):
    s = sintay(x,terms)
    c = costay(x,terms)

    if abs(s)<1e-12:
        raise ValueError("tan is undefined")
    
    return c/s

