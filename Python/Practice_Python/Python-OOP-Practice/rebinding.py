# Rebinding in Python refers to the process of changing the reference of a variable to point to a different object. In Python, variables are references to objects in memory, and when you rebind a variable, you are essentially making it refer to a new object.

def rebind(x):
    x = [ 233, 44, 5 ]
    print(f"Inside function: {x}")

nums = [1, 2, 3]
rebind(nums)
print(f"Original list: {nums}")

