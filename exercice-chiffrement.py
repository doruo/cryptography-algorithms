


def alphabet():
    return [chr(i) for i in range (65,91)]

def ChiffrementPermutation (k,m) :
    crypt = ''
    for x in m :
        for i in range (26) :
            if (x == alphabet()[i]) :
                crypt += k[i]
    return crypt

print (ChiffrementPermutation('CWHORLFMUZXAEIYJKDVNPQSTGB','PERMUTATION'))

def DechiffrementPermutation (k,c) :
    m = ''
    for x in c :
        for i in range(26) :
            if (x == k[i]) :
                m += alphabet()[i]
    return m

print (DechiffrementPermutation('CWHORLFMUZXAEIYJKDVNPQSTGB','JRDEPNCNUYI'))
