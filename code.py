# factorial
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

# fibonacci


def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
# power


def power(base, exponent):
    if exponent == 0:
        return 1
    else:
        return base * power(base, exponent - 1)
# gcd


def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)
# binary search


def binary_search(arr, target, low, high):
    if low > high:
        return -1  # Target not found
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid  # Target found at index mid
    elif arr[mid] > target:
        # Search in the left half
        return binary_search(arr, target, low, mid - 1)
    else:
        # Search in the right half
        return binary_search(arr, target, mid + 1, high)

  # uaege examples
print(factorial(5))  # Output: 120
print(fibonacci(10))  # Output: 55
print(power(2, 3))   # Output: 8
print(gcd(48, 18))   # Output: 6
arr = [1, 2, 3, 4, 5, 6]
target = 4
result = binary_search(arr, target, 0, len(arr) - 1)
if result != -1:
    print(f"Element {target} found at index {result}.")  # f means found
else:
    print(f"Element {target} not found in the array.")
