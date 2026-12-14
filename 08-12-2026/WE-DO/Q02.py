num = int(input("Enter the Number : "))
odd_value = num + num-1
for i in range(0,num):
    for j in range(i):
        print(" ",end=" ")

    for k in range(odd_value):
        print("*",end=" ")
        
    odd_value -= 2
    print("\n")