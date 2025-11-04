num= int (input("enter number:"))
num= abs(num)
mdigit =0
while num > 0:
    digit = num % 10
    if digit > mdigit:
        mdigit=digit
        num //=10
print("max number:" , mdigit)