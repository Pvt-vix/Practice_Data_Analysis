#passed by immutable object is passed by value and mutable object is passed by reference

def pass_by_value(num):

    x = 1 + num
    print(f"Inside function {x}")

num = 5 
pass_by_value(num)
print(f"Original number: {num}")

