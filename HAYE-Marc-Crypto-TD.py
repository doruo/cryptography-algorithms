# Exercice 1
# 1)
def Euclide (a,b) :
    if b == 0 :
        return a
    return Euclide(b,a%b)

print("-- EUCLIDE --")
print (Euclide(27,33))

# 2)
def euclideCompteur(a,b):
    if b==0:
        return (a,1)
    (p,c)=euclideCompteur(b,a%b)
    return (p,c+1)

print("-- EUCLIDE COMPTEUR --")
print(EuclideCompteur(27,33))

# 3)

print(len(bin(3**1000)))
print(len(bin(2**1000)))

print("-- EUCLIDE COMPTEUR 2 --")
print(EuclideCompteur(3**1000,2**1000))
print(EuclideCompteur(2**1000,3**1000))

# 4)

print("-- EUCLIDE COMPTEUR 3 --")
print(EuclideCompteur((3**1000) * (2**15), 2**1000))

# Exercice 2
# 1)

def EuclideEtendu(a,b):

    if b == 0:
        return (a,1,0)

    d,u,v = EuclideEtendu(b,a%b)
    d2,u2,v2 = (d,v,(u-(a//b)*v))

    return d2,u2,v2

print("-- EUCLIDE ETENDU --")
print(EuclideEtendu(127,239))

print("-- EUCLIDE ETENDU 2 --")
print(EuclideEtendu(2**500,(2**1000)-1))

def ExponentiationModulaire(a,b,n):

    d=1
    b2=bin(b)

    for i in b2 [2:]:
        d=(d*d)%n

        if i == '1':
            d=(d*a)%n
    return d

print("-- EXPONENTATION MODULAIRE --")
print(ExponentiationModulaire(739,8247,1023))


