# Making Table of Class, Section, and Stream

Class_XI = dict()
Sec_No = int(input("Enter the Number of Section of Class '11':"))

for i in range(0,Sec_No):
    Sec = input("Enter the Section :")
    Str = input("Enter the Stream :")
    Class_XI[Sec] = Str

print("Class",'\t',"Section",'\t',"Stream")
for j in Class_XI:
    print("XI",'\t',j,'\t\t',Class_XI[j])
