import math
n, k = map(int, input().split())
m = math.floor(n/2)
d = math.floor(m/(k+1))
c = m - d
l = n - m
print(d, c, l)