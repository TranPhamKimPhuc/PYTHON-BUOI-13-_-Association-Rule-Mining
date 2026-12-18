import numpy as np
print(np.__version__)


#tao mang voi cac phan tu la so 0
arr = np.zeros(5)
print(arr)

#tao mang voi cac phan tu la so 1
arr = np.ones(4)
print(arr)

#tao mang voi cac phan tu la so 2
arr = np.full(5,2)
print(arr)

#tao mang voi cac phan tu la so 3
arr = np.full(5,3)
print(arr)

#tao mang voi cac phan tu la so 4
arr = np.ones(5) * 4
print(arr)


#tao mang voi arange - tao 1 day so
arr = np.arange(1,10)
#arage(start, stop, step) - tao 1 day so tu start den stop voi buoc nhay la step - stop luon tru -1
print(arr)

#tao 1 day so voi step: 0 2-4-6-8-10
arr = np.arange(0, 11, 2)
print(arr)

#tao ra mot day so cach dieu nhau
arr = np.linspace(0,10,5)
print(arr)

#tao mot day so ngyuyen random
arr = np.random.randint(1,101, size=5)
print(arr)

#thao tac voi mang mot chieu - thu vien numy
arr = np.array([10,20,30,40,50]) #size bang 5 vi co 5 pt
print(arr[0]) #truy cap phan tu dau tien
print(arr[2])
print(arr[-1]) #truy cap phan tu cuoi cung
#print(arr.size[-1]) #truy cap phan tu cuoi cung bang size

#Slicing 
arr = np.array([10,20,30,40,50,60])
print(arr[1:4])
print(arr[:3])
print(arr[3:])

#modiflying elements
arr = np.array([10,20,30,40,50,60])
#cap nhat phan tu thu 2 thanh 99
arr[1] = 99
print(arr) 

#arr[1:4] = 0
#print(arr)

#arithmetic operations
arr = np.array([10,20,30,40])
print(arr + 5)
print(arr - 5)
print(arr * 2)
print(arr / 2)
print(arr ** 2)


#ham co ban
#Unseful properties - functions
arr = np.array([10,20,30,40,50])
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)


print(np.sum(arr))
print(np.mean(arr))
print(np.max(arr))
print(np.min(arr))
print(np.std(arr))

#filtering a using condition
scores = np.array([45,75, 60, 85, 95])
#print(scores >= 70)  #true false
#print(scores[scores >= 70]) #tra ra phan tu
print(np.sort(scores)) #sap xep tang dan
print (np.sort(scores)[::-1]) #sap xep giam dan

#tim diem tu 60 den 90
print(scores[(scores >= 60) & (scores <=90)])
scores[scores < 50] = 50
print(scores)


#tim theo dk - where
positions = np.where(scores >= 80)
print(positions)

#phan loai diem dat va chua dat
result = np.where(scores >= 80, "dat", "chua dat")
print(result)

#dem pt thoa dieu kien
print(np.sum(scores >= 70))
print(np.count_nonzero(scores >= 70))

#lay cac phan tu duy nhat
arr = np.array([10,20,10,30,20,40,30])
print(np.unique(arr)) #unique - lay phan tu khong trung

#dem so lan xuat hien cua cac phan tu

value, counts = np.unique(arr, return_counts=True)
print(value)
print(counts)


arr1 =np.array([10, 20 ,30])
arr2 = np.array([40, 50, 60])

 #noi hai mang voi nhau

result = np.concatenate((arr1, arr2))
print(result)

#them 1 phan tu
arr = np.array([10,20,30])
result = np.append(arr, 50) #them vao cuoi
print(result)

#xoa 1 phan tu 
arr = np.array([10,20,30,40,50])
result = np.delete(arr, 2) 
print(result)

#xoa nhieu vi tri
print(np.delete(arr, [0,1]))

#gioi han gia tri clip()
scores = np.array([-10, 30, 60, 90, 120])
result = np.clip(scores, 0, 100) #gioi han gia tri tu 0 den 100
print(result)

#chuyen doi kieu du lieu
result = arr.astype(float)
print(result)
print(result.dtype)

#ham lam tron so
arr = np.array([2.345, 4.577, 3.678])
print(np.round(arr, 2))
print(np.round(arr))


