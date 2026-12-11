n=abs(int(input()))
min_v=10
if n==0:
  print(0)
else:
  while n>0:
    digit=n%10
    if digit<min_v:
      min_v=digit
    n=n//10
  print(min_v)  
    