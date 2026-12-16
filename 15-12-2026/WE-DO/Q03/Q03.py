vowels = {'A','E','I','O','U'}
str = input("Enter the string : ").strip().upper()
v_count =0
c_count = 0

for i in range(len(str)):
    if(str[i] in vowels):
        v_count +=1
    elif(str[i].isalpha()):
        c_count += 1
        
print("Vowels Count : ",v_count)
print("Consonants Count : ",c_count)