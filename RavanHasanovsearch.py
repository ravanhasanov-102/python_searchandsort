'''Task 1'''

##import random
##a = [random.randint(0,5) for i in range(5)]
##x = int(input())
##k = 0
##for i in a:
##    if i == x:
##        print(k)
##    k += 1



'''Task 2'''


##def cem(a):
##    s = 0
##    while a:
##        s += a % 10
##        a //= 10
##    return s
##
##a = [int(x) for x in input().split()]
##for i in range (len(a)):
##    for j in range (len(a)-1-i):
##        if cem(a[j]) < cem(a[j+1]):
##            a[j],a[j+1] = a[j+1],a[j]
##print(a)


'''Task 4'''


##def selection(a):
##    for i in range(len(a)):
##        minn = i
##        for j in range(i+1,len(a)):
##            def boyuk(a):
##                for k in range(1,len(a)):
##                    if 'a' <= a[k] <= 'z' and 'A' <= a[k-1] <= 'Z':
##                        return a[k]
##            if boyuk(a[j]) < boyuk(a[minn]):
##                minn = j
##        if minn != i:
##            a[i], a[minn] = a[minn], a[i]
##    return a
##
##
##siy = []
##a = input()
##while a != ' ':
##    siy += [a]
##    a = input()
##
##print(selection(siy))


'''Task 5'''


def azalan(a):
    for i in range (len(a)):
        for j in range(len(a) - i - 1):
            if a[j] < a[j+1]:
                a[j],a[j+1] = a[j+1],a[j]
    return a

def artan(a):
    for i in range (len(a)):
        for j in range(len(a) - i - 1):
            if a[j] > a[j+1]:
                a[j],a[j+1] = a[j+1],a[j]
    return a

import random
a = [random.randint(-100,100) for i in range(10)]
s = []
print('Unsorted: ',a)
a = azalan(a)
print('First sort: ',a)
s = azalan(a[:len(a)//2]) + artan(a[len(a)//2:])
print('Second sort: ', s)


















































































