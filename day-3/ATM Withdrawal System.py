acc_bal=int(input())
wd_amt=int(input())
if wd_amt<=0:
  print("Invalid withdrawal amount")
elif(wd_amt%100!=0):
  print("Withdrawal amount must be a multiple of 100")
elif acc_bal<wd_amt:
  print("Insufficient balance")
elif acc_bal-wd_amt<1000:
  print("Minimum balance of Rs. 1000 must be maintained")
else:
  print("Remaining Balance:", acc_bal-wd_amt)
  

