import array as arr

val = arr.array("i", [1, 2, 3, 4, 5, 6, 7, 8, 9])

for i in range(0, len(val)):
    print(val[i], end=" ")

print("\n")

for x in val:
    print(x, end=",")

print("\n")
print(val.typecode)

##val.reverse() ## for reverse the array

##for i in range(0, len(val)):
##    print(val[i], end =" ,")

##val.insert(2,10) ## index number(2) and value(10) ## or insert(index, value) ## for insert the value in array

print("\n")
##for i in range(0, len(val)):
##    print(val[i],end = " ,")

##val[2] = 500

##print(val[i],end = " ,")
copyarray = arr.array (val.typecode,(x * 3 for x in val)) ## 3 is for multiply the value of array with 3 and stoe in copyarray

copyarray.pop(3) ### pop is use for remove the value from array  * 3 is index
for i in range(0, len(copyarray)):
    print(copyarray[i],end = " ")


    

