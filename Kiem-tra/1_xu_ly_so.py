try:
    n = int(input())
    if(n >= 100 and n <= 999):
        hang_tram = n//100
        n_new = n //10
        hang_chuc = n_new%10
        don_vi = n%10
        print(f"In Số Đảo ngược: {hang_tram}{hang_chuc}{don_vi}")
        if(don_vi == hang_tram):
            print("True")
        else:
            print("false")
        Armstrong = (hang_tram*hang_tram*hang_tram)+(hang_chuc*hang_chuc*hang_chuc)+(don_vi*don_vi*don_vi)
        if(n == Armstrong):
            print("True")
        else:
            print("false")   
    else:
        print("Nhap sai")
except ValueError:
    print("Loi")