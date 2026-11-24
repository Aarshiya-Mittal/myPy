# brute force method
def gcd(x,y):
    if x>y:
        t=y
    else:
        t=x
    while x%t!=0 or y%t!=0:
        t-=1
    gcd=t
    return gcd
x,y=map(int, input('Enter two numbers').split())
gcd=gcd(abs(x), abs(y))
print('Their gcd is', gcd)
