import time
import matrixlib
import numpy as np

import numpy as np
N, M, P = 1000, 3000, 3000
A = np.random.rand(N, M).tolist()
B = np.random.rand(M, P).tolist()

#  C++ pybind11 
start_cpp = time.perf_counter()
result_cpp = matrixlib.matmul(A,B)
end_cpp = time.perf_counter()
print(f"C++ (pybind11) matmul time: {end_cpp - start_cpp:.6f} seconds")

#  Pure Python nested loops 
def py_matmul(A, B):
    n = len(A)
    m = len(A[0])
    p = len(B[0])
    result = [[0.0]*p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            for k in range(m):
                result[i][j] += A[i][k]*B[k][j]
    return result

start_py = time.perf_counter()
result_py = py_matmul(A, B)
end_py = time.perf_counter()
print(f"Pure Python matmul time: {end_py - start_py:.6f} seconds")

#  NumPy dot 
A_np = np.array(A)
B_np = np.array(B)

start_np = time.perf_counter()
result_np = np.dot(A_np, B_np)
end_np = time.perf_counter()
print(f"NumPy matmul time: {end_np - start_np:.6f} seconds")
