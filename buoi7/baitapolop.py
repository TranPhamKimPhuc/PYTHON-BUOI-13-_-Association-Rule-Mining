import re

#cau 1
s1 = "Lop CNTT 2026 co 45 sinh vien"
s2 = "Khong co so nao"
s3 = "A1B2C3"

kq1 = re.findall(r'\d', s1)
kq2 = re.findall(r'\d', s2)
kq3 = re.findall(r'\d', s3)

print("So chu so:", len(kq1))
print("So chu so:", len(kq2))
print("So chu so:", len(kq3))

#cau 2

s1 = "Co 3 tao, 12 cam va 5 le"
s2 = "Nam 2026 lop co 40 ban"

kq1 = re.findall(r'\d+', s1)
kq2 = re.findall(r'\d+', s2)

ds1 = []
for i in kq1:
    ds1.append(int(i))

ds2 = []
for i in kq2:
    ds2.append(int(i))

print("Cac so:", ds1)
print("Tong:", sum(ds1))

print("Cac so:", ds2)
print("Tong:", sum(ds2))

#cau 3

def kiem_tra_mssv(s):
    return re.fullmatch(r'\d{10}', s)

ds_mssv = [
    "2274802010",
    "22748020",
    "22748A2010",
    "22748020101"
]

for s in ds_mssv:
    if kiem_tra_mssv(s):
        print("Hợp lệ")
    else:
        print("Không hợp lệ")

#cau 4

def kiem_tra_sdt(s):
    return re.fullmatch(r'0\d{9}', s)

ds_sdt = [
    "0912345678",
    "912345678",
    "09123456789",
    "0912-345-678"
]

for s in ds_sdt:
    if kiem_tra_sdt(s):
        print("Số điện thoại hợp lệ")
    else:
        print("Số điện thoại không hợp lệ")
#cau 5

def chuan_hoa(s):
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

ds_chuoi = [
    "   Xin chào   các bạn   ",
    "Python   là số   1"
]

for s in ds_chuoi:
    print(chuan_hoa(s))