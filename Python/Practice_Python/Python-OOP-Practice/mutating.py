# mutating in python refers to the ability of an object to change its state or contents after it has been created. Mutable objects can be modified in place, while immutable objects cannot be changed once they are created. Examples of mutable objects include lists, dictionaries, and sets, while examples of immutable objects include strings, tuples, and integers.

def mutate_list(nums):
    nums.append(34)
    print(f"Inside function, nums: {nums}")

nums = [1, 2, 3]
mutate_list(nums)
print(f"Original list: {nums}")
