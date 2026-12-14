age=int(input())
badgeFlag=int(input())
if (badgeFlag!=True):
    print("Badge Required")
else:
    if age>=18:
        print("Access Granted")
    else:
        print("Age requirement not met")