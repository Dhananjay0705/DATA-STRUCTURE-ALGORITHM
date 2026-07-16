from numpy import * 

val = linspace(10,20,5) ## 10 and 20 both inclue and divide into 5 parts 

for x in val:
    print(x,end = " ")


val1 = arange(10,20,2) ## 20 not include and 2 is for differnce like 10+2 = 12

print("\n")
for x in val1:
    print(x,end = " ")


print("\n")

val2 = logspace(10,20,2)  ## e ki power me jayega 20

for x in val2:
    print(x,end = " ")

print("\n")

val3 = full(10,5) ## 10 is size and 5 is value

for x in val3:
    print(x,end = " ")
    
print("\n")