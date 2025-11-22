print(f"{"==" * 100} Constant Time complexity{"==" * 100}")
def big_O_one(n):
    iteration = 0
    sum = n*(n+1)/2
    iteration+=1
    return f"for n={n}, Iteration = {iteration } Sum = {sum}"
print(big_O_one(5))
print(big_O_one(500))
print(big_O_one(50000))
print(big_O_one(5000000))
