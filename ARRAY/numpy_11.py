import numpy as np

num = np.array([1,2,3,4,5.4,6.8,7,8,9,"Str"]) 

for i in num:
    print(i,end =" ")

print("\n")
print(np.ndim(num))    