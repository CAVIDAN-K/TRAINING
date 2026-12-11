n=abs(int(input()))
evensum=0
oddsum=0
while n>0:
  digit=n%10
  if digit%2==0:
    evensum=evensum+digit
  else:
    oddsum=oddsum+digit
  n=n//10
print("Sum of even digits=",evensum,sep="")
print("Sum of odd digits=",oddsum,sep="")
    