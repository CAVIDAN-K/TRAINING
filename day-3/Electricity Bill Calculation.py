e_unit=int(input())
if e_unit<=100:
  e_unit=e_unit*2
elif e_unit>100 and e_unit<=200:
  e_unit=(100*2)+(e_unit-100)*3
elif e_unit>200 and e_unit<=300:
  e_unit=(100*2)+(100*3)+(e_unit-200)*5
elif e_unit>300:
  e_unit=(100*2)+(100*3)+(100*5)+(e_unit-300)*7
print("Electricity Bill: Rs.", e_unit)