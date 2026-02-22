MOD = 1000000007

def fd(k):
    if type(k) is bool:
        raise TypeError("Input must be an integer or a non-bool value.")
    
    if not isinstance(k, int):
        raise TypeError("Input must be an integer.")
    
    if k < 0:
        raise ValueError("Input must be a non-negative integer.")

    if k == 0: 
        return (0, 1)
    
    a, b = fd(k >> 1)
    two_b_minus_a = (2*b - a) % MOD
    c = (a * two_b_minus_a) % MOD
    d = (a*a + b*b) % MOD
    
    if k & 1:
        return (d, (c + d) % MOD)
    
    else:
        return (c, d)

def fib(n):
    return fd(n)[0]

print(fib(50000000) % 1000000007)
