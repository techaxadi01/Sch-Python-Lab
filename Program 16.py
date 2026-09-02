# Sum of Cumulative Elements of List

List = [1,3,5,7,8]
L_Sum = [List[0]]

for i in range(1,len(List)):
    L_Sum += [L_Sum[i-1]+List[i]]
    
print(L_Sum)
