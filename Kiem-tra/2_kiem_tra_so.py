import math
def la_so_chinh_phuong (n):
    n_new = math(str(n,2))
    if(n == n_new):
        print("True")
    else:
        print("false")
def la_so_nguyen_to(n):
    n = int(input())
    if(n >= 2 and n <= 100):
        if(n/n and n/1):
            print("True")
        else:
            print("false")
    else:
        print("false")
try:
    n = int(input())
    la_so_chinh_phuong(n)
    la_so_nguyen_to(n)
except ValueError:
    print("Loi")