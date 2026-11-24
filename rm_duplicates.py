L=[1,4,5,6,7,1,2,3,2,4,2,4]
p=0
while p!=len(L):
    q=p+1
    while q!=len(L):
        if L[p]==L[q]:
            L.pop(q)
        else:
            q+=1
    p+=1
print(L)
