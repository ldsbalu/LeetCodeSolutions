
n = 4
a = set()
while n != 1 and n not in a:
    a.add(n)
    total =0
    while n>0:
        digit = n % 10
        total += digit**2
        n = n//10
    n= total





print(n)