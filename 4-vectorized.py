import numpy as np

python_list = [1, 2, 3, 4, 5]

double_list = [x * 2 for x in python_list]

numpy_array = np.array(python_list)
double_array = numpy_array * 2

print(double_array)

