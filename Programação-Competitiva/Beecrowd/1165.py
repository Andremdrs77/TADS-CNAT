import math

N = int(input())

def primo(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    limite = math.isqrt(n)
    for c in range(3, limite + 1, 2):
        if n % c == 0:
            return False
    return True

for i in range(N):
    X = int(input())
    if primo(X):
        print(X, "eh primo")
    else:
        print(X, "nao eh primo")
