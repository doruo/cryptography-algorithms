import random

def Exponentiation_modulaire(a,b,n) :
    d = 1
    binB = bin(b)
    lenBinb = len(binB)

    for i in range(2 ,lenBinb , 1) :
        d = (d*d)%n
        if binB[i] == 1 :
            d = (d*a) % n

    return d

def genererUnPremier(b):
    essai = 0
    while True:
        k = random.randint(2**(b-1),(2**b)-1)
        essai = essai + 1
        if Exponentiation_modulaire(2,k-1,k)==1:
            return k,essai

def Encryptage(m,N,e) :
    return (m**e) % N

def Dechiffrage(c,N,d) :
    return (c**d) % N

print (Encryptage(1111,8633, 17))

def EuclideEtendu(a,b):

    if b == 0:
        return (a,1,0)

    d,u,v = EuclideEtendu(b,a%b)
    d2,u2,v2 = (d,v,(u-(a//b)*v))

    return d2,u2,v2

print (EuclideEtendu(88*96,17))