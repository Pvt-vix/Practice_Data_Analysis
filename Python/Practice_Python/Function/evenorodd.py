def even_or_odd(number):

    if number % 2 == 0:
        print(f"{number} is even")
    else:
        print(f"{number} is odd")


over_or = input("Enter a number: ")
even_or_odd(int(over_or))
