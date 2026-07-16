from numpy import *

zero = zeros(5) ## value is 0 and size is 5
print(zero)

print("\n")

one = array([1,2,3,4,5])
print(one)

print("\n")
two = array([[1,2,3],[4,5,6],[7,8,9]]) ## 2D ARRAY
print(two,"\n",ndim(two))

print("\n")

three = array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]]) ## 3D ARRAY ## pink 3 dimesional array, blue 2 dimensional array, yellow 1 dimensional array
print(three,"\n",ndim(three))