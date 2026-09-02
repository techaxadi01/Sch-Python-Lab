# Check whether Numnber is Perfect Number or Not

Sum = 0
Num = int(input("Enter the Number :"))

for i in range(1,Num):
    if Num%i == 0:
        Sum += i

if Sum == Num:
    print("'%d' is a Perfect Number" %(Num))
else :
    print("'%d' is not a Perfect Number" %(Num))
