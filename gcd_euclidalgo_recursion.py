# using euclid's algorithm
def findgcd(x,y):
    if x>y:
        x,y=y,x
    if y%x==0:
        gcd=x
    else:
        y,x=x,y%x
        return findgcd(x,y)
    return gcd
x,y=map(int, input('Enter two numbers').split())
gcd=findgcd(abs(x), abs(y))
print('Their gcd is', gcd)
