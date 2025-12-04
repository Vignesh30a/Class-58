def rti(a):
    r={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    inf=0
    for i in range(len(a)):
        if i+1<len(a) and r[a[i]]<r[a[i+1]]:
            inf-=r[a[i]]
        else:
            inf+=r[a[i]]
    return inf
a=input("Enter roman numeral:")
print(f"Integer form of {a} is {rti(a)}.")