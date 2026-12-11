n=int(input())
rev=0
sign=1
if n<0:
  sign=-1
  n=abs(n)
while n>0:
  digit=n%10
  rev=rev*10+digit
  n=n//10
print(rev*sign)
  
  
  