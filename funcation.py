# funcation
#create sequance of number in numpy
#we useing arange() funcation
#arange(start,stop,step)

'''import numpy as np
a=np.arange(1,11,1)
print(a)

#createing types  of matrix

#1create identity matrixes

import numpy as np
a=np.eye(3)
print(a)

#2zero matrix

import numpy as np
a=np.zeros((3,3))
print(a)

#3emty matrix

import numpy as np
a=np.empty((3,3))
print(a)

#4 full matrix
import numpy as np
a=np.full((3,3),8)
print(a)

#5once matrix
import numpy as np
a=np.once((3,2))
print(a)


#sequance


import numpy as np
a=np.logspace(0,2,3)
print(a)

#linspace(5 evanly space point btween 0 and 1)
import numpy as np
a=np.linspace(0,1,5)
print(a)'''

import numpy as np
a_1d = np.array([1,2,3])
a_2d = np.array([[1,2,3],[4,5,6]])
a_3d = np.array([[[1,2],[3,4],[5,6],[7,8]]])


print(a_1d.ndim)
print(a_2d.ndim)
print(())