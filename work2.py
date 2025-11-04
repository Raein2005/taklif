z = int(input("enter number:"))
if 10<= z <=99:
    fn =z//10
    ln =z%10
    num = ln * 10 + fn
    print("new number", num)
else:
    print("enter number once")