#khai bao dinh nghia ham
def check_number(n):
    if n % 2 == 0:
        return "even"
    return "odd"


def check_number_2(n):
    return n % 2 == 0 if "even" else "odd"

#goi ham
print(check_number(9)) #odd
print(check_number(18)) #even


#ham lamda
is_check = lambda x: "even" if x % 2 == 0 else "odd"

#goi ham
print (is_check(9)) #odd
print(is_check(18)) #even




