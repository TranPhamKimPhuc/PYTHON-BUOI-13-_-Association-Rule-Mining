import numpy as np
print(np.__version__)

#cau 1
arr = np.arange(5,20)
print(arr)
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)

#cau2
arr = np.arange(10,30)
print(arr)
print(arr[0])
print(arr[-1])
print(arr[0:5])
print(arr[15:])

#cau3
arr = np.array([6.5, 7.0, 8.5, 9.0, 5.5, 7.5])
print(arr)
tong = sum(arr)
print(tong /len(arr) + 0.5)
#thieu tinh diem trung binh

#4
arr =  np.random.randint(17, 40, size=10)
print(arr)
print(np.max(arr))
print(np.min(arr))
tong = sum(arr)
trungbinh = tong /len(arr)
print(trungbinh)

#
import numpy as np


import numpy as np

# ==========================================
# BAI 5 - MANG 2 CHIEU VA TRUY CAP
# ==========================================

print("\n========== BAI 5 ==========")

# Tao ma tran 3 hang, 4 cot
a = np.arange(1, 13).reshape(3, 4)

print("Ma tran:")
print(a)

# Lay phan tu hang 2, cot 3
print("Hang 2, cot 3:", a[1, 2])

# Lay hang dau tien, cot cuoi cung
print("Hang dau tien, cot cuoi:", a[0, -1])

# Lay vung con 2x2
print("Vung con 2x2:")
print(a[0:2, 1:3])


#cau 6
b = np.arange(1, 25)

print("Mang ban dau:")
print(b)
print("Shape ban dau:", b.shape)
c = b.reshape(4, 6)

print("Ma tran 4x6:")
print(c)
print("Shape:", c.shape)
d = b.reshape(3, 8)

print("Ma tran 3x8:")
print(d)
print("Shape:", d.shape)


#cau 7
diem = np.array([
    9, 4, 7, 8, 5, 6,
    10, 3, 7.5, 8.5, 6.5, 4.5
])
print("Danh sach diem:")
print(diem)
diem_gioi = diem[diem >= 8]
print("Diem tu 8 tro len:", diem_gioi)
diem_yeu = diem[diem < 5]
print("Diem duoi 5:", diem_yeu)
diem_kha = diem[(diem >= 6) & (diem < 8)]
print("Diem tu 6 den duoi 8:", diem_kha)

#cau 8
diem = np.array([
    [8, 7, 9],
    [6, 8, 7],
    [9, 9, 8],
    [7, 6, 8]
])

print("Ma tran diem:")
print(diem)
tong = np.sum(diem, axis=1)
print("Tong diem tung sinh vien:", tong)
tb_sinh_vien = np.mean(diem, axis=1)
print("Trung binh tung sinh vien:", tb_sinh_vien)
tb_mon = np.mean(diem, axis=0)
print("Trung binh tung mon:", tb_mon)

#cau 9
nhom1 = np.array([8, 7, 9, 6])
nhom2 = np.array([5, 8, 7, 9])
print("Nhom 1:", nhom1)
print("Nhom 2:", nhom2)
mang_chung = np.concatenate((nhom1, nhom2))
print("Mang sau khi ghep:")
print(mang_chung)
phan1, phan2 = np.split(mang_chung, 2)
print("Phan 1:", phan1)
print("Phan 2:", phan2)



#cau 10
diem = np.array([
    [8, 7, 9, 8],
    [6, 5, 7, 6],
    [9, 9, 8, 10],
    [4, 6, 5, 7],
    [7, 8, 9, 8]
])

print("Ma tran diem:")
print(diem)
tb_sinh_vien = np.mean(diem, axis=1)
print("Trung binh tung sinh vien:")
print(tb_sinh_vien)
tb_mon = np.mean(diem, axis=0)
print("Trung binh tung mon:")
print(tb_mon)
vi_tri = np.argmax(tb_sinh_vien)
diem_cao_nhat = np.max(tb_sinh_vien)
print("Sinh vien co diem trung binh cao nhat:", vi_tri + 1)
print("Diem trung binh cao nhat:", diem_cao_nhat)
so_diem_duoi_5 = np.sum(diem < 5)
print("So diem duoi 5:", so_diem_duoi_5)

