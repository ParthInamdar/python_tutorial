def add(a,b):
    return (a+b)

def is_even(n):
    if n%2 == 0:
        return True
    else:
        return False

def square_list(numbers):
    result = []
    for n in numbers:
        result.append(n*n)
    return result

print(add(2,3))
print(is_even(5))
print(square_list([2,4,6,8]))
