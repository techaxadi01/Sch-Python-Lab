# Table of Details (Capital and Currency) of Different Countries

Main = dict()
Lmt = int(input("Enter Number of Entries :"))

for i in range(0,Lmt):
    Con = input("Enter the Name of the Country :")
    Cap = input("Enter its Capital :")
    Cur = input("Enter its Currency :")
    Main[Con] = (Cap,Cur)

print("Country",'\t',"Capital",'\t',"Currency")
for j in Main.keys():
    print(j,'\t\t',Main[j][0],'\t\t',Main[j][1])
print()


To_Print = str(Main.keys())
To_Remove = ['dict_keys','[',']','(',')','\'']
for Char in To_Remove:
    To_Print = To_Print.replace(Char,'')
print('    ',To_Print,'    ')
print()

Srh = input("Enter the Country to be Searched :")
if Srh in Main.keys():
    print("Country",'\t',"Capital",'\t',"Currency")
    print(Srh,'\t\t',Main[Srh][0],'\t\t',Main[Srh][1])
