x=input('?: ')
n=int(x)
def last_dig(num):
    number=int(num)
    if len(num)==1:
        return number, None
    return number%10, number//10

def digits(num):
    number=int(num)
    L=[]
    for i in range(0,len(num)):
        y,z=last_dig(num)
        L.append(y)
        if z==None:
            break
        num=str(z)
    return L
L=digits(x)
print(L)
even=False
odd=False
for i in L[::2]:
    if i%2==0:
        even=True
for i in L[1::2]:
    if i%2!=0:
        odd=True

if odd==True and even==True:
    print('Nice number!')
else:
    print('Not a nice number')
