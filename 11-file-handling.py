import numpy as np

array = np.loadtxt("data.csv", delimiter=",", dtype=str, skiprows=1)
array = np.genfromtxt("data.csv", delimiter=",", dtype=str, skip_header=1)

np.save('data.npy', array)

loaded_array = np.load('data.npy')

print(loaded_array)