def bin_first(A,x):
    low=0
    high=len(A)-1
    answer=-1
    while low<=high:
        mid=(low+high)//2
        if A[mid]==x:
            answer=mid
            high=mid-1
        elif A[mid]<x:
            low=mid+1
        else:
            high=mid-1
    return answer

print(bin_first([1,1,1,1,1,1,2,2,2,4,5,9], 2))
