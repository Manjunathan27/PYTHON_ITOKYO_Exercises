Number=int(input("Enter the number: "))
for i in range(1,Number+1):
    for j in range(1,Number+1):
        if(i==j):
            print("",end=" ")
        else:
            print("✓",end=" ")  
    print("\n")
