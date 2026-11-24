#method 1
a=0
b=1
c=1
print(a,b,c, end=' ')
while True:
  a=b
  b=c
  c=b+a
  print(c, end=' ')

#method 2
def fibonacci(num):
  if num<=1:
    return num
  else:
    return fibonacci(num-1)+fibonacci(num-2)
n=int(input('enter no'))  
for i in range(n):
    print(fibonacci(i))
