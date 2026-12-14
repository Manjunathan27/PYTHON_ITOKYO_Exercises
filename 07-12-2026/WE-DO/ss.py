
for i in range(1,37):
    for j in range(1,175):
        if i==1 or i==36:
            print('-',end="")
        elif (i == 3 or i == 33) and (3 <= j <= 170):
            print("-", end="")
        elif (j == 3 or j == 170) and (3 <= i <= 33):
            print("|", end="")
        elif (i==2 and j==7):
            print("Board")
        elif (i==2 and j==95):
            print("|Jumps")
        elif (i==2 and j==98):
            print("|Game Info")
        elif j==1 or j==174:
            print("|",end="")
        elif (j==99) and(4<=i<=32):
            print("|",end="")
        elif (j==129) and(4<=i<=32):
            print("|",end="")
        else:
            print(" ",end="")
    print()