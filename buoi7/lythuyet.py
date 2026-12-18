import re

# print(r'/b')
# print(re.search(r'python', 'i love python'))

kq = re.search(r'meo', "con meo mau den")
print(kq.group()) #tra ve cai chuoi tim duoc
print(kq.span()) #cho biet vi tri (index)
if kq:
    print("Tim thay")
else:
    print("khong tim thay")

#lop ky tu:, \w, \s, .
#\d (chu so) | ['2', '0', '2', '6']
#findall laf tim tat ca chuoi so
print(re.findall(r'\d', 'nam 2026'))
#\d+ la day so lien nhau | ['20', '170']
print(re.findall(r'\d+', "toi nam nay 20 tuoi, cao 170cm"))
#\w+ de lay tung tu - khong lay cac ky tu dat biet
print(re.findall(r'\w+', "I love, Python!"))
#\s la khoang trang
print(re.sub(r'\s', '_', "lap tren python"))
#. la bat ky cac ky tu | . -> day dien chi 1 ky tu | ['cat', 'cut']
print(re.findall(r'c.t', "cat cut ct coat"))

#tap ky tu[...]
#tim nguyen am
print(re.findall(r'[aeoiu]', "hello world"))

#khoang ky tu [a-z]
print(re.findall(r'[A-Z]', "hoc python tai VLU"))
print(re.findall(r'[a-z]', "hoc python tai VLU"))
print(re.findall(r'[0-9]', "hoc python tai VLU 2026")) #\d (chu so)

#toan tu phu dinh \ tim va giu lai so dien thoai
print(re.sub(r'[^0-9]','', "090-123 (34234)")) #^ la khong phai

#luong tu (lap bao nhieu lan
#vi du: * va +
print(re.findall(r'ab*', "a ab abb"))
print(re.findall(r'ab+', "a ab abb"))

#? 
print(re.findall(r'colou?r', "color colour"))

#{} la dung n lan
print(re.findall(r'\d{4}', "sinh nam 2005, tot nghiep 2027"))

#{n.m} tu n den m lan
print(re.findall(r'\d{2,3}', "5 47 123 9"))

#vi tri ^, $, \b
#^ -> bat dau chuoi
#$ ->ket thuc chuoi

s = "xin chao"
print(re.search(r'^xin', s))
print(re.search(r'^chao', s))
print(re.search(r'chao$', s))

#/b tim nguyen 1 tu
s = "on one gone on"
print(re.findall(r'on', s))
print(re.findall(r'\bon\b', s))

#hoac | va nnhom ()
print(re.findall(r'cho|meo', "nha toi co mot con cho va mot con meo"))

#nhom () de lay tung phan
kq = re.search(r'(\w)@(\w+)\.com', 'Email: phuc@gmail.com')
print(kq.group())
print(kq.group(1))
print(kq.group(2))

#tach ngay thang nam
kq = re.search(r'(\d{2})/(\d{2})/(\d{4})', "hom nay la ngay 20/11/2026")
ngay, thang, nam = kq.groups()
print(ngay, thang, nam)
print(kq.group())

#cac ham thuong dung
#match, search, fullmatch
s = "abs123"
print(re.match(r'\d+', s))
print(re.search(r'\d+', s))
print(re.fullmatch(r'\d+', s))
print(re.fullmatch(r'\w+', s))

#sub de thay the
print(re.sub(r'\d', '*', 'ma so pin: 1234'))

#sub co the xoa khoang trong
s = 'xin    chao cac    ban'
print(re.sub(r'\s+', ' ', s))

#split de tach thheo nhieu dau
print(re.split(r'[,:]', 'tao, cam: xoai'))

#kiem tra mssv 10 chu so
def kiem_tra_mssv(s):
    return re.fullmatch(r'\d{10}', s)
print(kiem_tra_mssv("1239084040"))
print(kiem_tra_mssv("123908404000101"))


def kiem_tra_sdt(s):
    return re.fullmatch(r'0\d{9}', s)
print(kiem_tra_sdt("09627221"))

text = "lien he: an@gmail.com hoac binh@vlu.com"
print(re.findall(r'\S+@\S', text))


#doi dinh dang ngay dd/mm/yy thang yyyy-mm-dd
print(re.sub(r'(\d{2})/(\d{2})/(\d{4})', r'\3-\2-\1', "ngay 20/11/2026"))

#dem so tu trong cau
cau = "python la ngon ngu de hoc!"

tu = re.findall(r'\w+', cau)

print(tu)
print(len(tu))