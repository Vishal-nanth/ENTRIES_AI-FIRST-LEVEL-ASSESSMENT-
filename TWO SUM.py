
n=int(input("Enter the size of array:"))
bag=[]
arr=[]
Target=int(input("Enter Targt Value:"))
for i in range(n):
    val=int(input("Enter number:"))
    arr.append(val)
for i in range(n):
    need=Target-i
    if need in bag:
        print([bag[need],i])
    bag.append(i)
    
        
    
