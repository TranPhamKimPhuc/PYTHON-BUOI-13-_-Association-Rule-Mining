def calculate_average(scores):
    total = 0
    for i in scores:
        total += i
    return total / len(scores)

scores = [8, 7, 9, 6, 10]
print(calculate_average(scores))