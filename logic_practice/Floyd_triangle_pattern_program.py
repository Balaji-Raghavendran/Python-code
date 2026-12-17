num = int(input("enter a value:"))
count = 1
for i in range(1,num+1):
    for j in range(1,i+1):
        print(count,end=" ")       #prints the count value
        count += 1           #each time stores the previous count values and iterates new value for count
    print()