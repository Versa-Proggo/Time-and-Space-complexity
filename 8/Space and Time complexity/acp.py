import time
def multiply_one_iteration(a,b):
 start=time.time()
 result=a*b
 end=time.time()
 print(f"1 iteration: {result}, Time taken:{end-start:.6f} seconds.")
def multiply_n_iterations(a,b):
 result=0
 iteration=0
 start=time.time()
 for i in range(b):
  result+=a
  iteration+=1
 end=time.time()
 print(f"N iterations: {result}, Iterations:{iteration}, Time taken:{end-start:.6f} seconds.")
a=int(input("Enter 'a' for a*b: "))
b=int(input("Enter 'b' for a*b: "))
multiply_one_iteration(a,b)
multiply_n_iterations(a,b)
