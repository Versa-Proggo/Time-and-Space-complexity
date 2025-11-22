print(f'{"=="*30} Constant Time Complexity {"=="*30}')
def big_O_one(n):
    iteration=0
    total=n*(n+1)//2
    iteration+=1
    return f"for n={n}, Iteration={iteration}, Sum={total}"
print(big_O_one(5))
print(big_O_one(500))
print(big_O_one(50000))
print(big_O_one(5000000))
print(f'{"=="*10} Linear Time Complexity: O(n) {"=="*10}')
def big_O_N(n):
    iteration=0
    total=0
    for i in range(1,n+1):
        total+=i
    iteration+=1
    return f"for n={n}, Iteration={iteration}, Sum={total}"
print(big_O_N(5))
print(big_O_N(500))
print(big_O_N(50000))
print(f'{"=="*10} Quadratic Time Complexity: O(n^2) {"=="*10}')
def big_O_N2(n):
    iteration=0
    total=0
    for i in range(1,n+1):
        for j in range(1,n+1):
            total+=1
    iteration+=1
    return f"for n={n}, Iteration={iteration}, Sum={total}"
print(big_O_N2(5))
print(big_O_N2(10))

