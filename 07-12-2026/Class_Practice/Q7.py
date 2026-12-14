value = int(input("Enter the Number : "))
for i in range(1,101):
    if(i%5==0):
        continue
    if(i==value):
        break
    print(i,end=" ")