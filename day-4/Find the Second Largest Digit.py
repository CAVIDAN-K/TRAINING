num=abs(int(input()))
m1=-1
m2=-1
if num==0:
  print("-1")
else:
  while num>0:
    digit=num%10
    if digit>m1:
      m2=m1
      m1=digit
    elif digit<m1 and digit>m2:
      m2=digit
    num=num//10
  print(m2)