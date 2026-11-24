#recursion + memoisation
def rec_memo(n, memo={}):
    if n==1:
        return 0
    if n==2:
        return 1
    
    if n in memo:
        return memo[n]
    memo[n]=rec_memo(n-1, memo)+rec_memo(n-2, memo)
    return memo[n]

print(rec_memo(100))
