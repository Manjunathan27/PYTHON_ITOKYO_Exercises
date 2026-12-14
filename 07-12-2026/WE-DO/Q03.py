sum=0
count=0
while(True):
    number=int(input())
    if(number>0):
        sum=sum+ number;
    count=count+1;
    if(number==0):
        break;
print(sum)