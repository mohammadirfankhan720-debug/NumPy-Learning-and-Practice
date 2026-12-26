#without arrys
python_list=[1,2,3,4,5,]
print(python_list)

#with arrys
import numpy as np 
numpy_array=np.array([1,2,3,4,5])
print(numpy_array)

#one dimensial arrys
import numpy as np 
ar_1d = np.array([10,20,30,40,50])
print(ar_1d)

# tow dimensial arrys
import numpy as np

arr_2d = np.array([[1,2,3],
                   [4,5,6,],
                   [7,8,9,]])
print(arr_2d)

#multi-dimentinal arreys
#matrix
matrix = np.array([[2,3,4],
                   [8,9,10],
                   [11,12,13]])
print(matrix)

#attributes in array
import numpy as np
a=np.array([[10,20,30,],
           [40,50,60]])
print(a)

print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)
print(a.itemsize)
print(a.nbytes)
print(a.T)

#indexing and slicing
#indexing and slicing
import numpy as np
a=np.random.randint(1,50,size=(6,2))
print(a)

a=a.reshape(2,6)