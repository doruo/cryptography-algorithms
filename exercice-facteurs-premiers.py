from math import *
# ex: f(n) : le plus petit diviseur =/= 1 et premier
def f (n) :
    div = 2

    # f(n) paire
    if n%div == 0 :
        return div

        # sinon f(n) impaire
    div = 3
    max = int (sqrt(n))

    while not n%div==0 or n%div<=max :
        div += 2

    return div

def g(n) :
    p = f(n)
    q = n // p

    if (p == n) :
        return [p]
    return [p] + g(q)