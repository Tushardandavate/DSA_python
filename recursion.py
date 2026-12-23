# 1. What is Recursion?
# Recursion is a programming technique in which a function calls itself to solve a problem.

# Instead of solving the entire problem at once, we break it into smaller versions of the same problem.


# A recursive function has two important components:
# 1. Base Case: The condition that stops recursion.
# 2. Recursive Case: The part where a function calls itself.
# Remember: Without a base case, recursion can continue indefinitely until Python raises a RecursionError.


# 1. Head Recursion
# Head Recursion: When a recursive function calls itself before executing the remaining operations, it is called Head Recursion.

# In simple words, the recursive call happens first, and the remaining statements execute after the recursive call returns.


def fun(n):
    if n == 0:
        return

    print(n)
    fun(n - 1)

# Tail Recursion: When a recursive function calls itself as its last operation, it is called Tail Recursion.

# In simple words, the recursive call is the last statement executed by the function.

def count(n):
    if n == 0:                                                                           
        return

    print(n)
    count(n - 1)


# Recursion using parameterss
# When we pass values as arguments to a recursive function and update those values in every recursive call, it is called recursion using parameters.
# 
def print_num(i, n):

    if i > n:
        return

    print(i)

    print_num(i + 1, n)


print_num(1, 5)


# functional recursion : we return the values

def func(n):
    if n==1:
        return 1
    return n + func(n-1)

# Time complexity : o(n)
# Space complexity : o(n) -> Stack spaced

# Factorial using recursion
def fact(n):
    if n==1 or n==0:
        return 1
    return n * fact(n-1)
        

print(fact(5))

# Time complexity : o(n)
# Space complexity : o(n) -> Stack spaced









































