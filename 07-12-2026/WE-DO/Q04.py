Starting = int(input("Enter the starting value: "))
Ending = int(input("Enter the ending value: "))
count = 0
total = 0
for i in range(Starting, Ending + 1):
    if i < 2:
        continue
    for j in range(2, i):
        if i % j == 0:
            break
    else:
        print(i)
        count += 1
        total += i
print("Number of primes:", count)
print("Sum of primes:", total)

