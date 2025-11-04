number= input("enter number bigger than 9: ")
first = int(number[0])
second = int(number[1])
a = first ** second
b = second ** first
print(f"{first}^{second}=",a)
print(f"{second}^{first}=",b)