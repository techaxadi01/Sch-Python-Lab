# Remove Odd Numbers from the List

List = [2,7,12,5,10,15,23]
i = a = 0

while i-a < len(List):
    if List[i-a]%2 != 0:
        List.pop(i-a)
        a += 1
    i += 1

print("List without Odd Numbers :  '%a'" %(List))
