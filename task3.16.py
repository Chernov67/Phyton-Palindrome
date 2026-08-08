#РЕШЕНИЕ С ПОМОЩЬЮ СТРОКИ
rev_num = ""
num = int(input())
ch_num = num
while ch_num:
    rev_num += str(ch_num % 10)
    ch_num //= 10
if int(rev_num) == num:
    print('YES')
else:
    print('NO')

#РЕШЕНИЕ В ДВЕ СТРОКИ
a = int(input())
print(str(a) == str(a)[::-1])

#РЕШЕНИЕ МАТЕМАТИЧЕСКИ
a = int(input())
res = 0
number = a
while a:
    res *= 10
    res += a % 10
    a //= 10
print(res == number)