amount=int(input("pls enter amount for withdraw:"))
note1=amount//100
note2=(amount%100)//50
note3=((amount%100)%50)//10
print("note of 100 pound", note1)
print("note of 50 pound", note2)
print("note of 10 pound", note3)