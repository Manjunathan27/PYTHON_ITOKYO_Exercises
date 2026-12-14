num = int(input("Enter the Number : "))

odd = 1

for i in range(num):
    for j in range(num-i-1):
        print(" ", end=" ")

    for k in range(odd):
        print("*", end=" ")

    odd += 2
    print()

odd -= 4

for i in range(num-1):
    for j in range(i+1):
        print(" ", end=" ")

    for k in range(odd):
        print("*", end=" ")

    odd -= 2
    print()