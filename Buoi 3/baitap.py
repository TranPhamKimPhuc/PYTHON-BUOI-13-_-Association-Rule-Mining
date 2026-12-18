import numpy as np
print(np.__version__)

print("BAI 1")
arr = np.array([78, 55, 90, 65, 88, 45])
print(np.max(arr))       # Điểm cao nhất
print(np.min(arr))       # Điểm thấp nhất
print(np.argmax(arr))    # Index điểm cao nhất
print(np.argmin(arr))    # Index điểm thấp nhất
print(np.sort(arr))
print(np.sort(arr)[::-1])

print("BAI 2")
scores = np.array([35, 60, 75, 45, 90, 80, 50])
print(scores[(scores >= 50) & (scores < 80)])
print(np.count_nonzero((scores >= 50) & (scores < 80)))

print("BAI 3")
arr = np.array([10, 20, 10, 30, 20, 10, 40])
value, counts = np.unique(arr, return_counts=True)
print(value)
print(counts)

print("BAI 4")
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

result = np.concatenate((arr1, arr2))
print(result)

result = np.append(result, 7)
print(result)

result = np.delete(result, 2)
print(result)

print("BAI 5")
arr = np.array([100, 150, 120, 200, 180])
print(np.sum(arr))
print(np.cumsum(arr))    # Doanh thu lũy kế
print(np.diff(arr))      # Chênh lệch giữa hai ngày liên tiếp

print("BAI 6")
arr = np.array([45, 120, -5, 75, 95, 60])

result = np.clip(arr, 0, 100)
result = np.round(result).astype(int)
print(result)

result = np.where(result >= 50, "Đạt", "Không đạt")
print(result)

print("BAI 7")
arr = np.array([12, 25, 38, 41, 56, 69])
print(arr[::-1])
print(arr[-3:])
print(arr[::2])

print("BAI 8")
scores = np.array([10, 25, 30, 45, 50, 65, 70])
scores[scores < 30] = 0
scores[scores > 60] = 100
print(scores)

print("BAI 9")
scores = np.array([15, 30, 45, 30, 60, 30, 75])
print(np.where(scores == 30)[0][0])    # Index đầu tiên
print(np.where(scores == 30)[0])       # Tất cả index
print(np.count_nonzero(scores == 30))

print("BAI 10")
arr = np.array([12, 18, 25, 30, 42, 55])
print(np.all(arr > 10))
print(np.any(arr > 50))
print(np.all((arr >= 10) & (arr <= 60)))

print("BAI 11")
arr = np.array([12, 7, 24, 31, 46, 53, 60, 75])
print(arr[arr % 2 == 0])
print(arr[arr % 2 != 0])
print(np.count_nonzero(arr % 2 == 0))
print(np.count_nonzero(arr % 2 != 0))

print("BAI 12")
scores = np.array([45, 78, 90, 55, 62, 88, 35, 95, 70, 48])
print(np.mean(scores))
print(np.count_nonzero(scores >= 50))
print(scores[scores >= 80])
print(np.max(scores))
print(np.min(scores))
print(np.count_nonzero(scores >= 50) / scores.size * 100)

print("BAI 13")
products = np.array([101, 102, 101, 103, 102, 104, 101, 103])
value, counts = np.unique(products, return_counts=True)
print(value)
print(counts)
print(value[np.argmax(counts)])

print("BAI 14")
arr = np.array([12, 25, 37, 48, 59, 72, 85])
print(arr[np.argmin(np.abs(arr - 50))])    # Giá trị gần 50 nhất
print(np.argmin(np.abs(arr - 50)))         # Index tương ứng
print(arr[np.argmin(np.abs(arr - 70))])    # Giá trị gần 70 nhất
print(np.argmin(np.abs(arr - 70)))         # Index tương ứng

print("BAI 15")
arr1 = np.array([10, 20, 30, 40])
arr2 = np.array([30, 40, 50, 60])

result = np.concatenate((arr1, arr2))
print(result)
print(np.intersect1d(arr1, arr2))
print(np.union1d(arr1, arr2))    # Không trùng lặp, đã tăng dần
print(np.sort(result))          # Sắp xếp mảng nối tăng dần

print("BAI 16")
revenue = np.array([100, 120, 90, 150, 180, 160, 200])
print(np.sum(revenue))
print(np.cumsum(revenue))
print(np.diff(revenue))
print(np.argmax(revenue) + 1)    # Ngày tính từ 1

print("BAI 17")
arr = np.array([20, 40, 60, 80, 100])
print(np.min(arr))
print(np.max(arr))
print((arr - np.min(arr)) / (np.max(arr) - np.min(arr)))

print("BAI 18")
scores = np.array([-10, 25, 60, 85, 105, 70])
result = np.clip(scores, 0, 100)
print(result)
print(np.count_nonzero(scores < 0))
print(np.count_nonzero(scores > 100))