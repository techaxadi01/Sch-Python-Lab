# List out Prime Numbers

Num = int(input("Enter the Limt :"))
Prime_no = [2]

for i in range(1,Num):
    a = 0
    for j in Prime_no:
        if (i+1)%j != 0:
            a += 1

    if a == len(Prime_no):
        Prime_no.append(i+1)

print("Prime Numbers are :\n",Prime_no)
