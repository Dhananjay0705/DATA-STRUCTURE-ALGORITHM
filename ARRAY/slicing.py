import array as arr

val = arr.array('i',[1,2,3,4,5,6,7,8,9])

a = val[2:-3] ## slicing the array from index 2 to 6 


for i in range(0,len(a)):
    print(a[i],end =" ")

print("\n")

b = val[::-1] ## slicing the array in reverse order

for i in range(0,len(b)) :
    print(b[i],end = " ")

print("\n")

num = arr.array('i',[])

n = int(input("Enter the number of elements in array : "))

for i in range(0,n) :
    num.append(int(input("Enter the next  element :")))

for i in num:
    print(i,end ="  ")



    