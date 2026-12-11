n=int(input())
temp=n
rev=0
if n==0:
  print("YES")
else:
  while n>0:
    digit=n%10
    rev=(rev*10)+digit
    n=n//10
  if temp==rev:
    print("YES")
  else:
    print("NO")