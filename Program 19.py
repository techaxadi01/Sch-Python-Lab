# Find Sum of Numbers Endding with '3'

List = [33,13,92,99,3,12]
Sum = 0

print("The List is '%a'" %(List))
print()

for i in List:
    if type(i) == int:
        if i%10 == 3:
            Sum += i
        
print("Sum of Numbers Endding with '3' is '%d'" %(Sum))
