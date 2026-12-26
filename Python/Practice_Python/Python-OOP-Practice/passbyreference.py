# its basically mutable object is passed by reference and immutable object is passed by value


def add_item(nums):
    nums.append(44)
    print("Inside function, nums:", nums)


nums = [1, 2, 3]
add_item(nums)
print("Original list:", nums)

