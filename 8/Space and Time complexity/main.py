import time
def sum_number(n):
 start=time.time()
 sum_n=n*(n+1)//2
 end=time.time()
 print(f"Sum of first {n} numbers is {sum_n}. Time taken:{end-start:.6f} seconds.")
sum_number(5)
def sum_numbers(n):
 sum_n=0
 iteration=0
 start=time.time()
 for i in range(1,n+1):
  sum_n+=i
  iteration+=1
 end=time.time()
 print(f"Total iterations:{iteration}, Sum:{sum_n}, Time taken:{end-start:.6f} seconds.")
sum_numbers(2)
sum_numbers(20)
sum_numbers(200)
sum_numbers(50000000)
def square_time(n):
 sum_sq=0
 iteration=0
 start=time.time()
 for i in range(1,n+1):
  sum_sq+=i**2
  iteration+=1
 end=time.time()
 print(f"n={n}, Sum of squares={sum_sq}, Iterations={iteration}, Time taken:{end-start:.6f} seconds.")
square_time(2)
square_time(3)
square_time(4)
