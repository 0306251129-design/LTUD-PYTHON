m = int(input())
n = int(input())

x = int(input())
gan_nhat = x

for i in range(n - 1):
    x = int(input())
    if abs(x - m) < abs(gan_nhat - m):
        gan_nhat = x

print(gan_nhat)
print(abs(gan_nhat - m))
