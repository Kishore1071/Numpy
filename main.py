import numpy as np

array = np.array([1, 2, 3, 4])

print(type(array))

new_list = list(array)

print(type(new_list))

new_list.append(5)

print(new_list)

array = np.array(new_list)

print(array)