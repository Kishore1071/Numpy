import sys
import numpy as np

a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

array = np.array(a)

print(sys.getsizeof(a))
print(array.nbytes)