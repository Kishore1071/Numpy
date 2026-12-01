# int32 int64 float32 float64 bool complex64 complex128 string(U32 or U-some-value) object (for any python object)

import numpy as np

number_array = np.array([1, 2, 3, 4, 5])

float_array = np.array([1.0, 2.0, 3.0, 4.0, 5.0])

bool_array = np.array([True, False, True, False, True])

complex_array = np.array([1 + 2j, 3 + 4j, 5 + 6j])

string_array = np.array(['Hello', 'World', 'Numpy', 'is', 'awesome'])

object_array = np.array([1, 'Hello', 3.14, True, [1, 2, 3]], dtype=object)

# print(type(number_array))
print(number_array.dtype)