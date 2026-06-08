num = [2,5,9,7]

num[3] = 3
num.sort(reverse=True)
num.insert(2,0)
num.pop(1)
num.remove(0)
print(num)
print(f'a lista tem {len(num)} elementos')


a = [1,2,3,4]
b = a[:]
b[2] = 8
b.remove(2)
print(a)
print(b)
