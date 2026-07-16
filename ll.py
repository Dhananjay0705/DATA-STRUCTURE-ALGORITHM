from numpy import *

arr = [10,45,69,788]

largest = arr[0]

for num in arr:
    if num > largest:
        largest = num

print("Largest Element in array = ",largest)        


print("\n")

print(max(arr)) ## max function is used to find the largest element in array