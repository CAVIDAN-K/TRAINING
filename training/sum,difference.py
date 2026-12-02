
a, b = map(int, input().split())

print(a + b)
print(a - b)
print(a * b)

q = abs(a) // abs(b)
r = abs(a) % abs(b)

if(a<0 or b<0):
  q=q*-1
  r=r*-1
print(q)
print(r)
  
