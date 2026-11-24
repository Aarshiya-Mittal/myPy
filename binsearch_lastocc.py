def bin_last(A,x):
    low=0
    high=len(A)-1
    ans=-1
    while low<=high:
        mid=(low+high)//2
        if A[mid]==x:
            ans=mid
            low=mid+1
        elif A[mid]<x:
            low=mid+1
        else:
            high=mid-1
    return ans

print(bin_last([1,1,1,1,1,1,2,2,2,4,5,9], 1))
