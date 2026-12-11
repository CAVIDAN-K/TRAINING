cus_age=int(input())
tic_price=int(input())
if cus_age<12:
  dis=tic_price*0.50
elif cus_age<=25:
  dis=tic_price*0.20
elif cus_age>25 and cus_age<=59:
  dis=tic_price*0.0
else:
  dis=tic_price*0.30
final_price=tic_price-dis
print("Discount: Rs.", dis)
print("Final Ticket Price: Rs.", final_price)



