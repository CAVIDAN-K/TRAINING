m1=int(input())
m2=int(input())
m3=int(input())
m4=int(input())
m5=int(input())
tot=m1+m2+m3+m4+m5
avg=tot/5
if(avg>=90 and avg<=100):
  grade="A"
elif(avg>=80 and avg<=89):
  grade="B"
elif(avg>=70 and avg<=79):
  grade="C"
elif(avg>=60 and avg<=69):
  grade="D"
elif(avg>=50 and avg<=59):
  grade="E"
else:
  grade="Fail"
print("Total Marks:", tot)
print(f"Average Marks: {avg:.2f}")
print("Grade:", grade)

