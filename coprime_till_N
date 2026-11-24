#return a list of all numbers less than or equal to N, that are coprime with N.
import math
n=280
def prime(num):
        for i in range(2, math.floor(num**0.5+1)):
            if num%i==0:
                return False
        return True
def factor(n):
    L=[]
    while n%2==0:
        L.append(2)
        n=n//2
    for i in range(3, math.floor(n**0.5 + 1)):
        if n%i==0:
            L.append(i)
            if prime(n//i):
                L.append(n//i)
            n=n//i
    fac=[]
    for i in L:
        if i not in fac:
            fac.append(i)
    return fac
fac=factor(n)
def coprime(n):
    L=list(range(1,n+1))
    print(L)
    for i in fac:
        for j in L:
            if j%i==0:
                L.remove(j)
    return len(L)
print(coprime(n))
    
