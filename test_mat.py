import matrixlib
import time

A = [[1,2,3],[4,5,6]]
B = [[1,2],[3,4],[5,6]]
start = time.perf_counter()
res = matrixlib.matmul(A,B)
end = time.perf_counter()

print(f"time taken :{end-start:.8f} seconds")

for row in res:
    print(row)
