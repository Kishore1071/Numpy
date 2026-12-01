import numpy as np

one_dimensional = np.array([1, 2, 3, 4, 5])

two_dimensional = np.array(
    [
        [1, 2, 3],
        [4, 5, 6]
    ]
)

three_dimensional = np.array(
    [
        [
            [1, 2, 3],
            [4, 5, 6]
        ],
        [
            [7, 8, 9],
            [10, 11, 12]
        ]
    ]
)

print(one_dimensional.ndim)
print(two_dimensional.ndim)
print(three_dimensional.ndim)