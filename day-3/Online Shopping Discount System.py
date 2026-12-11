total_purchase_amount=float(input())
if(total_purchase_amount>10000):
  discount =total_purchase_amount*0.20
elif(total_purchase_amount>=5000 and total_purchase_amount<=10000):
  discount =total_purchase_amount*0.10
elif(total_purchase_amount>=2000 and total_purchase_amount<=4999):
  discount =total_purchase_amount*0.05
else:
  discount =0
fb=total_purchase_amount-discount 
print(f"Discount Amount: {discount :.2f}")

print(f"Final Bill: {fb:.2f}")

  