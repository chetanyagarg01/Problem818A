
n, k = map(int, input().split())
d = (n//2)//(k+1) 
c = k*d
l = n - c - d 
print(d, c, l)