def find_max(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c

print(find_max(1, 7, 4))
print(find_max(9, 7, 4))
