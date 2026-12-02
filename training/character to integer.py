a = int(input().strip())
b = int(input().strip())
c = int(input().strip())

greatest = a if (a >= b and a >= c) else (b if b >= c else c)
print(greatest)