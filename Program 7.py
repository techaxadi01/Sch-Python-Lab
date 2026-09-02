# Check whether Numnber is Armstrong Number or Not

Sum = 0
Num = int(input("Enter a Number (3-Digit) :"))
OP = str(Num)

for i in OP:
    D = int(i)
    Sum += D**3

if Sum == Num:
    print("'%d' is a Armstrong Number" %(Num))
else:
    print("'%d' is not a Armstrong Number" %(Num))
