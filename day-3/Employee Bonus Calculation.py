sal=int(input())
exp=int(input())
if sal>=0:
  if exp>=0:
    if exp >10:
      bon=(sal*0.20)
    elif exp>=6 and exp<=10:
      bon=(sal*0.15)
    elif exp>=3 and exp<=5:
      bon=(sal*0.10)
    elif exp<3:
      bon=(sal*0.05)
    sal=sal+bon
print("Bonus: Rs.", bon)
print("Final Salary: Rs.", sal)
  
    