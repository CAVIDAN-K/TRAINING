import math
n=int(input())
fact=0
if n==0:
  fact=1
while n>0:
  digit=n%10
  digit=math.factorial(digit)
  fact=fact+digit
  n=n//10
print(fact)