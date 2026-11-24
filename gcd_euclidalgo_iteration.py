# using euclid's algorithm and iteration
def findgcd(x,y):
    if x>y:
        x,y=y,x
    while y%x!=0:
        y,x=x,y%x
    gcd=x
    return gcd
x,y=map(int, input('Enter two numbers').split())
gcd=findgcd(abs(x), abs(y))
print('Their gcd is', gcd)
