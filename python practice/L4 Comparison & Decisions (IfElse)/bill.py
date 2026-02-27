bill= int(input("apka bill kitna hua?"))
if bill>= 5000:
    print("apko 500 ka discount milega")
    bill = bill - 500
    print("aapka final bill hai", bill)
else:
    print("apka bill 5000 se kam h apko discount ni milsakta")
    print("apka final bill hai", bill)