import math
def la_tam_giac(a, b, c):
    if(a> 0 and b > 0 and c > 0 and (a+b)> c and (a+c)>b and (b+c) > a):
        print("True")
    else:
        print("false")

def la_tam_giac(a, b, c):
    P = a + b +c
    p = P/2
    S = math.sqrt[p(p-a)(p-b)(p-c)]


try:
    a = int(input())
    b = int(input())
    c = int(input())
except ValueError:
    print("Loi kieu du lieu")             